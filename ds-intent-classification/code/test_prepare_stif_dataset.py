"""Unit tests for prepare_stif_dataset.py."""

from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import prepare_stif_dataset as psd


class TestCleanText(unittest.TestCase):
    def test_replaces_placeholders_and_punctuation_spaces(self) -> None:
        raw = "xxxuserxxx , min no resi xxxnumberxxx xxxnumberxxx tgl xxxdatexxx hub xxxphonexxx !"
        cleaned = psd.clean_text(raw)
        self.assertEqual(
            cleaned,
            "min no resi 123456 tgl 12 Desember hub 08123456789!",
        )

    def test_replaces_single_number_percent_time_money_email(self) -> None:
        raw = "diskon xxxpercentxxx jam xxxtimexxx bayar xxxmoneyxxx ke xxxemailxxx utk xxxnumberxxx item ."
        cleaned = psd.clean_text(raw)
        self.assertEqual(
            cleaned,
            "diskon 10% jam 10:00 bayar 50000 ke user@email.com utk 2 item.",
        )

    def test_strips_quote_padding(self) -> None:
        raw = 'tertulis " terjadi kesalahan pada sistem " mohon solusinya .'
        self.assertEqual(
            psd.clean_text(raw),
            'tertulis "terjadi kesalahan pada sistem" mohon solusinya.',
        )


class TestFilteringAndDomain(unittest.TestCase):
    def test_rejects_multi_speaker_and_short_text(self) -> None:
        self.assertFalse(psd.is_valid_utterance("cust : halo pak driver : siap"))
        self.assertFalse(psd.is_valid_utterance("oke min"))
        self.assertTrue(psd.is_valid_utterance("halo min ada yang bisa ditanya?"))

    def test_excludes_telco_and_banking_noise(self) -> None:
        self.assertFalse(psd.is_relevant_domain("gimana cara ambil paket data mytelkomsel?"))
        self.assertFalse(psd.is_relevant_domain("saldo atm bni kepotong tapi uang tidak keluar"))
        self.assertFalse(psd.is_relevant_domain("nagih utang ke temen pas lagi kaya"))
        self.assertFalse(psd.is_relevant_domain("min cara menambah masa aktif kartu loop gmna?"))
        self.assertFalse(psd.is_relevant_domain("min layanan grabfood error lagi trouble"))
        self.assertFalse(psd.is_relevant_domain("admin mengapa pengemudinya jauh-jauh"))
        self.assertFalse(psd.is_relevant_domain("iya kak terimakasih sudah datang ke galeri indosatnya"))
        self.assertFalse(psd.is_relevant_domain("halo kartu debit saya ga ada cvv nya"))

    def test_keeps_logistics_and_general_cs(self) -> None:
        self.assertTrue(psd.is_relevant_domain("min paketan saya resi 123456 kok stuck ya"))
        self.assertTrue(psd.is_relevant_domain("terima kasih banyak kak bantuannya"))
        self.assertTrue(psd.is_relevant_domain("selamat sore admin"))


class TestExactLabelingRubric(unittest.TestCase):
    def test_escalation_beats_greeting_and_order(self) -> None:
        self.assertEqual(
            psd.classify_intent("selamat sore min. paket saya rusak saat sampai mohon solusinya"),
            ("escalation", False),
        )
        self.assertEqual(
            psd.classify_intent("mau pesan tiket tapi selalu tertulis error dan gagal"),
            ("escalation", False),
        )
        self.assertEqual(
            psd.classify_intent(
                "halo. paket saya dengan no resi 2 tidak ada pergerakan dari kemarin. tolong konfirmasi nya"
            ),
            ("escalation", False),
        )
        self.assertEqual(
            psd.classify_intent("tolong respon dm saya ya. makasih"),
            ("escalation", False),
        )

    def test_order_faq_other_greeting_priority(self) -> None:
        self.assertEqual(
            psd.classify_intent("alamat pengirim jl ahmad yani 22 makassar"),
            ("order", False),
        )
        self.assertEqual(
            psd.classify_intent("halo min, bagaimana syarat kirim cairan aman ga?"),
            ("faq", False),
        )
        self.assertEqual(
            psd.classify_intent("apakah alamat pengirim harus ditulis lengkap?"),
            ("faq", False),
        )
        self.assertEqual(
            psd.classify_intent("iya kak terima kasih, sudah normal lagi"),
            ("other", False),
        )
        self.assertEqual(
            psd.classify_intent("selamat sore admin, lagi online hari ini?"),
            ("greeting", False),
        )

    def test_greeting_with_disqualifier_falls_back_for_review(self) -> None:
        self.assertEqual(
            psd.classify_intent("selamat malam! ada paket yang perlu dicek"),
            ("out_of_context", True),
        )
        self.assertEqual(
            psd.classify_intent("halo ini kalimat yang sangat panjang tentang hal lain di luar sapaan singkat"),
            ("out_of_context", True),
        )

    def test_unmatched_maps_to_out_of_context_with_need_review(self) -> None:
        self.assertEqual(
            psd.classify_intent("barang kiriman ini warna merah ukuran besar"),
            ("out_of_context", True),
        )


class TestEndToEndBuild(unittest.TestCase):
    def test_stacks_deduplicates_and_writes_schema(self) -> None:
        pairs = [
            {
                "split": "train",
                "informal": "halo min , paket sy blm sampai . tolong cek resi xxxnumberxxx",
                "formal": "halo admin , paket saya belum sampai . tolong cek resi xxxnumberxxx .",
            },
            {
                "split": "dev",
                "informal": "terima kasih min",
                "formal": "terima kasih admin",
            },
            {
                "split": "test",
                "informal": "terima kasih min",  # duplicate after clean
                "formal": "cust : halo driver : iya",  # multi-speaker dropped
            },
        ]
        rows, stats = psd.build_dataset(pairs, start_id=361)
        self.assertEqual(stats["raw_pairs"], 3)
        self.assertEqual(stats["stacked_candidates"], 6)
        self.assertEqual(stats["dropped_invalid"], 1)
        self.assertEqual(stats["dropped_duplicate"], 1)
        self.assertEqual(len(rows), 4)
        self.assertEqual([r["id"] for r in rows], ["361", "362", "363", "364"])
        self.assertEqual(rows[0]["intent"], "escalation")
        self.assertEqual(rows[0]["sumber_data"], "stif_indonesia_informal")
        self.assertEqual(rows[1]["sumber_data"], "stif_indonesia_formal")

        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "out.csv"
            psd.write_csv(rows, out_path)
            with out_path.open("r", encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(
                    reader.fieldnames,
                    ["id", "text", "intent", "sumber_data", "need_review"],
                )
                loaded = list(reader)
                self.assertEqual(len(loaded), 4)


if __name__ == "__main__":
    unittest.main()
