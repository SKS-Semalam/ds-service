# Dokumentasi Pipeline Dataset Intent: `ds-intent-classification`

Dokumentasi teknis untuk pipeline pembersihan dan pelabelan dataset chat Bahasa Indonesia dari [`haryoaw/stif-indonesia`](https://huggingface.co/datasets/haryoaw/stif-indonesia) agar kompatibel dengan skema 6 intent Go Saudagar (`dataset_intent.csv`).

---

## 1. Tujuan & Konteks

Dataset referensi awal (`dataset_intent.csv`) berisi `360` baris sintetis yang terbagi rata (`60` baris per kelas) ke dalam 6 intent:

`greeting`, `faq`, `order`, `escalation`, `other`, `out_of_context`.

Untuk memperkaya variasi bahasa percakapan nyata (termasuk singkatan dan gaya bahasa informal maupun formal), pipeline di `ds-service/ds-intent-classification/` mengambil `2.499` pasangan ujaran dari `haryoaw/stif-indonesia` (`train.csv`: `1.922`, `dev.csv`: `214`, `test.csv`: `363`), menumpuk kolom `informal` dan `formal`, membersihkan noise serta topik di luar domain logistik/CS, lalu menerapkan pelabelan berbasis aturan (*Exact Labeling Rubric*).

---

## 2. Alur Pemrosesan (`code/prepare_stif_dataset.py`)

Pipeline berjalan tanpa dependensi eksternal (murni **Python 3 standard library**):

1. **Unduh & Cache Split (`fetch_splits`):** mengambil `train.csv`, `dev.csv`, dan `test.csv` ke `data/raw/` (lewati unduhan bila cache sudah ada, atau gunakan `--refresh`).
2. **Penggabungan & Penumpukan (`stack_pairs`):** menggabungkan ketiga split lalu memisahkan setiap pasangan menjadi 2 baris kandidat (`4.998` baris total):
   - Baris `informal` → `sumber_data = "stif_indonesia_informal"`
   - Baris `formal` → `sumber_data = "stif_indonesia_formal"`
3. **Normalisasi Teks (`clean_text`):**
   - Menghapus token anonimisasi `@?xxxuserxxx` beserta tanda baca yatim di awal kalimat.
   - Mengganti token berurutan `(xxxnumberxxx )+` menjadi `123456` dan `xxxnumberxxx` tunggal menjadi `2`.
   - Mengganti `xxxphonexxx` → `08123456789`, `xxxdatexxx` → `12 Desember`, `xxxpercentxxx` → `10%`, `xxxtimexxx` → `10:00`, `xxxmoneyxxx` → `50000`, `xxxemailxxx` → `user@email.com`.
   - Menghapus spasi sebelum tanda baca (`min .` → `min.`) dan merapikan spasi di dalam tanda kutip.
4. **Filter Struktural & Deduplikasi (`is_valid_utterance`):**
   - Membuang skrip multi-pembicara (`cust : ... driver : ...`), teks `< 8` karakter, atau teks tanpa karakter alfanumerik.
   - Menghapus duplikat persis berdasarkan `text.casefold()`.
5. **Filter Domain (`is_relevant_domain`):**
   - Mengecualikan topik non-pengiriman seperti paket data/pulsa/telko (`paket data`, `kuota`, `sinyal`, `telkomsel`, `indosat`, `kartu halo/loop`), perbankan/e-wallet (`atm`, `saldo`, `transfer`, `ovopayday`), utilitas (`token pln`, `tiket ka`), dan ride-hailing (`gofood`, `grabfood`, `ojol`, `pengemudi`), kecuali bila terdapat istilah pengiriman fisik eksplisit (`resi`, `kurir`, `ekspedisi`, `kargo`, `ongkir`, `jne`, `jnt`, `tiki`, `sicepat`, `ons`).
   - Mempertahankan ujaran logistik/pengiriman maupun sapaan/pertanyaan/keluhan/terima kasih CS umum.

---

## 3. Aturan Pelabelan (*Exact Labeling Rubric*)

Setiap baris yang lolos filter dievaluasi secara independen oleh `classify_intent(text)` dengan urutan prioritas ketat berikut:

| Prioritas | Intent | Kriteria Aturan | `need_review` |
|---|---|---|---|
| 1 | `escalation` | Keluhan kerusakan/kehilangan/keterlambatan (`rusak`, `hilang`, `stuck`, `belum sampai`, `tidak ada pergerakan/balasan`), kegagalan sistem (`error`, `gagal`, `tidak bisa`), permintaan bantuan/tindak lanjut admin (`follow up`, `tolong cek/respon/konfirmasi`). Mengalahkan sapaan pembuka maupun kata `order`. | `false` |
| 2 | `faq` | Pertanyaan kebijakan, syarat, cara, biaya, estimasi, atau alasan (`bagaimana`, `gimana`, `apakah`, `syarat`, `cara`, `tarif`, `ongkir`, `estimasi`, `berapa`, `kenapa`, `mengapa`). | `false` |
| 3 | `order` | Pengisian atau pembaruan field pesanan/pengiriman tanpa keluhan/pertanyaan (`alamat pengirim/penerima/asal`, `tambah item`, `nomor penerima`, `atas nama`, `ubah alamat`, `kode pos`). | `false` |
| 4 | `other` | Ucapan terima kasih, konfirmasi, atau penundaan (`terima kasih`, `makasih`, `oke`, `siap`, `sudah normal`, `tunggu ya`). | `false` |
| 5 | `greeting` | Sapaan singkat murni (≤ 8 kata) tanpa kata pemicu permintaan/pertanyaan/komplain (`halo`, `hai`, `selamat pagi/siang/sore/malam`, `lagi online`). | `false` |
| 6 | `out_of_context` | **Fallback** untuk semua baris yang tidak cocok dengan aturan 1–5 sehingga ditandai untuk peninjauan manual. | `true` |

---

## 4. Skema Output & Hasil Eksekusi

File hasil disimpan di `ds-service/ds-intent-classification/data/stif_indonesia_cleaned.csv` dengan kolom:

`id,text,intent,sumber_data,need_review`

- **`id`:** bilangan bulat berurutan mulai `361` s.d. `2181` (melanjutkan `id` maksimal `360` pada `dataset_intent.csv`).
- **Statistik proses:**
  - `raw_pairs`: `2.499`
  - `stacked_candidates`: `4.998`
  - `dropped_invalid`: `2`
  - `dropped_duplicate`: `39`
  - `dropped_off_domain`: `3.136`
  - `kept_rows`: **`1.821`** (`need_review=false`: `1.233`, `need_review=true`: `588`)
- **Distribusi kelas hasil:**
  - `escalation`: `592`
  - `faq`: `444`
  - `other`: `197`
  - `out_of_context`: `588` (`need_review=true`)
  - `order`: `0`
  - `greeting`: `0`

> **Catatan tindak lanjut:** Mayoritas baris `stif-indonesia` berasal dari keluhan dan tanya-jawab CS di Twitter, sehingga kelas `order` dan `greeting` murni tidak muncul setelah filter. Gunakan `need_review=true` (`588` baris `out_of_context`) untuk kurasi manual atau gabungkan secara selektif dengan `dataset_intent.csv` sambil menjaga keseimbangan kelas saat pelatihan model.

---

## 5. Pengujian & Verifikasi

Unit test tersedia di `code/test_prepare_stif_dataset.py` (11 kasus uji `unittest` meliputi normalisasi placeholder/tanda baca, filter domain & multi-pembicara, prioritas rubric, fallback `out_of_context`, dan ekspor CSV):

```bash
cd ds-service/ds-intent-classification
python3 -m unittest discover -s code -p "test_*.py" -v
python3 code/prepare_stif_dataset.py
```
