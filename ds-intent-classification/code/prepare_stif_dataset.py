"""Download, clean, domain-filter, and rule-label haryoaw/stif-indonesia.

Produces a CSV compatible with GoSaudagar's 6-intent schema plus a
`need_review` column for unmatched rows labeled as `out_of_context`.
"""

from __future__ import annotations

import argparse
import csv
import re
import urllib.request
from pathlib import Path

BASE_URL = "https://huggingface.co/datasets/haryoaw/stif-indonesia/resolve/main"
SPLITS = ("train", "dev", "test")
DEFAULT_START_ID = 361
MIN_TEXT_LENGTH = 8

PLACEHOLDER_REPLACEMENTS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"@?\bxxxuserxxx\b", re.IGNORECASE), ""),
    (re.compile(r"(?:\bxxxnumberxxx\b\s*){2,}", re.IGNORECASE), "123456 "),
    (re.compile(r"\bxxxnumberxxx\b", re.IGNORECASE), "2"),
    (re.compile(r"\bxxxphonexxx\b", re.IGNORECASE), "08123456789"),
    (re.compile(r"\bxxxdatexxx\b", re.IGNORECASE), "12 Desember"),
    (re.compile(r"\bxxxpercentxxx\b", re.IGNORECASE), "10%"),
    (re.compile(r"\bxxxtimexxx\b", re.IGNORECASE), "10:00"),
    (re.compile(r"\bxxxmoneyxxx\b", re.IGNORECASE), "50000"),
    (re.compile(r"\bxxxemailxxx\b", re.IGNORECASE), "user@email.com"),
    (re.compile(r"\bxxx[a-z0-9_]+xxx\b", re.IGNORECASE), ""),
)

MULTI_SPEAKER_RE = re.compile(r"\b(cust|driver|admin|cs|user)\s*:", re.IGNORECASE)
HAS_ALNUM_RE = re.compile(r"[a-z0-9]", re.IGNORECASE)

# Strong indicators of unrelated telco, banking, utility, or ride-hailing chatter.
NON_SHIPPING_EXCLUDE_RE = re.compile(
    r"\b("
    r"paket\s+data|paketan\s+data|paket\s+internet|paket\s+yellow|paket\s+nelpon|"
    r"paket\s+sms|paket\s+telpon|paket\s+telepon|paket\s+\d+\s*(?:gb|mb)|"
    r"paketan\s+\d+\s*(?:gb|mb)|pulsa\w*|kuota\w*|mytelkomsel|telkomsel\w*|indosat\w*|"
    r"galeri\s+indosat\w*|grapari|kartu\s+(?:loop|halo|sim|perdana|as|xl|tri|debit|kredit)|masa\s+aktif|"
    r"xl\b|axis\b|tri\b|smartfren|by\.?u|sinyal|jaringan|simcard|vocher|voucher|"
    r"limited\s+access|internet|wifi|fup|mode\s+pesawat|perangkat\s+hp|\b[345]\s*g\b|"
    r"atm|saldo|rekening|transfer|mbanking|m-banking|internet\s+banking|cvv|"
    r"bni|bri|bca|mandiri|cimb|cashback|ovopayday|ovo\w*|gopay|dana|shopeepay|"
    r"gofood|grabfood|goride|gocar|gojek|grab|ojol|onbid|"
    r"driver\w*|pengemudi\w*|token\s+pln|\bpln\b|tiket\s+(?:ka|kereta|pesawat|bioskop)"
    r")\b",
    re.IGNORECASE,
)

# Physical shipping terms override exclusion only when clearly about parcel delivery.
STRICT_SHIPPING_RE = re.compile(
    r"\b(resi|kurir|ekspedisi|kargo|cargo|ongkir|jne|jnt|j&t|tiki|sicepat|ons|"
    r"pengiriman|paket\s+rusak|paket\s+hilang|paketan|alamat\s+(?:pengirim|penerima))\b",
    re.IGNORECASE,
)

DOMAIN_INCLUDE_RE = re.compile(
    r"\b("
    r"paket|paketan|resi|kirim|pengiriman|ongkir|barang|kurir|ekspedisi|"
    r"jne|jnt|j&t|tiki|sicepat|ons|kargo|cargo|pesanan|order|alamat|"
    r"penerima|pengirim|admin|min|mimin|kak|cs|tolong|bantu|bantuannya|"
    r"kendala|error|eror|gangguan|solusi|komplain|kecewa|follow\s*up|"
    r"makasih|terima\s+kasih|terimakasih|halo|hai|selamat\s+(?:pagi|siang|sore|malam)|"
    r"izin\s+tanya|tanya|mohon|gimana|bagaimana|apakah"
    r")\b",
    re.IGNORECASE,
)

# Rule-based Exact Labeling Rubric patterns (checked strictly in priority order).
ESCALATION_RE = re.compile(
    r"\b("
    r"rusak|hilang|stuck|sobek|dibongkar|tertinggal|komplain|kecewa|kesal|kesel|"
    r"parah|lambat\w*|lemot|susah|error|eror|gangguan|gagal|kendala|masalah|"
    r"solusi|follow\s*up|eskalasi|refund|kembalikan|balikin|darurat|hubungi\s+siapa|"
    r"muter\s*-\s*muter|berputar\s*-\s*putar|menjauhi|"
    r"belum\s+sampai|blm\s+sampai|ga\s+sampai|gak\s+sampai|tidak\s+sampai|tdk\s+sampai|"
    r"sampai\s+sekarang\s+(?:belum|blm|ga|gak|tidak|tdk)|"
    r"belum\s+diantar|blm\s+diantar|belum\s+terima|blm\s+terima|"
    r"belum\s+diterima|blm\s+diterima|belum\s+masuk|blm\s+masuk|"
    r"tidak\s+ada\s+(?:perubahan|pergerakan|kabar|bal[ae]san)|"
    r"(?:tdk|ga|gak|belum|blm|belom)\s+ada\s+(?:perubahan|pergerakan|kabar|bal[ae]san)|"
    r"tidak\s+bisa|tdk\s+bisa|ga\s+bisa|gak\s+bisa|gk\s+bisa|g\s+bisa|gabisa|"
    r"mohon\s+dibantu|tolong\s+dibantu|tolong\s+bantu|minta\s+bantu|bantuannya|"
    r"tolong\s+(?:min|admin|kak|cek|periksa|proses|perbaiki|tindak|atasi|kirim|antar|respon\w*|balas|baca|konfirmasi)|"
    r"mohon\s+(?:cek|periksa|proses|perbaiki|tindak|atasi|solusi|respon\w*|konfirmasi)|"
    r"(?:bisa|tolong)\s+(?:cek|periksa)\s+dm"
    r")\b",
    re.IGNORECASE,
)

# Order-entry utterances supply or edit shipment fields without asking policy questions or complaining.
ORDER_RE = re.compile(
    r"\b("
    r"(?:alamat|almt)\s+(?:pengirim|penerima|asal)|"
    r"tambah\s+item|kirimannya\s+berupa|nomor\s+penerima|atas\s+nama|"
    r"pesanan\s+baru|ubah\s+alamat|ganti\s+alamat|detail\s+pesanan|"
    r"kode\s+pos|berat\s+paket"
    r")\b",
    re.IGNORECASE,
)

FAQ_RE = re.compile(
    r"\b("
    r"bagaimana|gimana|gmn|apakah|apa\s+aja|apa\s+saja|syarat|aturan|ketentuan|"
    r"karantina|cara|tarif|ongkir|biaya|estimasi|berapa|tanya\s+dong|"
    r"izin\s+tanya|mau\s+tanya|kapan|kenapa|mengapa|kemungkinan\s+menghubungi|"
    r"(?:aman|bisa|boleh)\s+(?:ga|gak|kah|tidak|tdk|kan)"
    r")\b",
    re.IGNORECASE,
)

OTHER_RE = re.compile(
    r"\b("
    r"terima\s+kasih|terimakasih|makasih|makasi|thanks|thank\s+you|thx|tq|"
    r"oke|ok|okay|siap|baik\s+(?:kak|min|admin)|paham|mengerti|"
    r"sudah\s+normal|sdh\s+normal|sudah\s+bisa|sdh\s+bisa|"
    r"nanti\s+(?:saya|aku|sy)|tunggu\s+ya|ditunggu|noted"
    r")\b",
    re.IGNORECASE,
)

GREETING_RE = re.compile(
    r"\b("
    r"halo|hallo|hello|hai|hi|assalamualaikum|permisi|salam\s+kenal|"
    r"selamat\s+(?:pagi|siang|sore|malam)|"
    r"(?:pagi|siang|sore|malam)\s+(?:min|admin|kak|mimin)|"
    r"lagi\s+online|aktif\s+hari\s+ini"
    r")\b",
    re.IGNORECASE,
)

GREETING_DISQUALIFIER_RE = re.compile(
    r"\b(resi|paket|paketan|ongkir|kirim|cek|periksa|dm|tanya|tolong|mohon|kenapa|mengapa|kok|bisa)\b",
    re.IGNORECASE,
)


def fetch_splits(raw_dir: Path, refresh: bool = False) -> list[dict[str, str]]:
    """Download (if needed) and load train, dev, and test splits from stif-indonesia."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    pairs: list[dict[str, str]] = []

    for split in SPLITS:
        local_path = raw_dir / f"{split}.csv"
        if refresh or not local_path.exists():
            url = f"{BASE_URL}/{split}.csv"
            urllib.request.urlretrieve(url, local_path)

        with local_path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                pairs.append(
                    {
                        "split": split,
                        "informal": row.get("informal", ""),
                        "formal": row.get("formal", ""),
                    }
                )
    return pairs


def stack_pairs(pairs: list[dict[str, str]]) -> list[tuple[str, str]]:
    """Stack informal and formal texts from each pair as separate candidate rows."""
    stacked: list[tuple[str, str]] = []
    for pair in pairs:
        stacked.append((pair.get("informal", ""), "stif_indonesia_informal"))
        stacked.append((pair.get("formal", ""), "stif_indonesia_formal"))
    return stacked


def clean_text(text: str) -> str:
    """Normalize placeholders, pre-tokenized punctuation spaces, and stray artifacts."""
    cleaned = str(text)
    for pattern, replacement in PLACEHOLDER_REPLACEMENTS:
        cleaned = pattern.sub(replacement, cleaned)

    # Remove spaces before punctuation and inside quote padding.
    cleaned = re.sub(r"\s+([.,?!:;])", r"\1", cleaned)
    cleaned = re.sub(r'"\s+([^"]*?)\s+"', r'"\1"', cleaned)
    # Collapse duplicated punctuation left behind after mention removal (e.g., ", ,").
    cleaned = re.sub(r"(?:,\s*){2,}", ", ", cleaned)
    # Strip orphaned leading/trailing commas or colons left by removed mentions.
    cleaned = re.sub(r"^[\s,:;\-–]+", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def is_valid_utterance(text: str) -> bool:
    """Reject multi-speaker scripts and noisy fragments that are too short."""
    if len(text) < MIN_TEXT_LENGTH:
        return False
    if MULTI_SPEAKER_RE.search(text):
        return False
    if not HAS_ALNUM_RE.search(text):
        return False
    return True


def is_relevant_domain(text: str) -> bool:
    """Keep logistics and general CS messages while dropping telco/banking noise."""
    if NON_SHIPPING_EXCLUDE_RE.search(text) and not STRICT_SHIPPING_RE.search(text):
        return False
    return bool(DOMAIN_INCLUDE_RE.search(text))


def classify_intent(text: str) -> tuple[str, bool]:
    """Apply the Exact Labeling Rubric priority rules; fallback to out_of_context."""
    if ESCALATION_RE.search(text):
        return "escalation", False
    if FAQ_RE.search(text):
        return "faq", False
    if ORDER_RE.search(text):
        return "order", False
    if OTHER_RE.search(text):
        return "other", False
    if GREETING_RE.search(text) and not GREETING_DISQUALIFIER_RE.search(text) and len(text.split()) <= 8:
        return "greeting", False
    return "out_of_context", True


def build_dataset(
    pairs: list[dict[str, str]], start_id: int = DEFAULT_START_ID
) -> tuple[list[dict[str, str]], dict[str, int]]:
    """Run stack, clean, filter, deduplicate, and rule-based labeling end-to-end."""
    stacked = stack_pairs(pairs)
    seen: set[str] = set()
    output_rows: list[dict[str, str]] = []
    stats: dict[str, int] = {
        "raw_pairs": len(pairs),
        "stacked_candidates": len(stacked),
        "dropped_invalid": 0,
        "dropped_duplicate": 0,
        "dropped_off_domain": 0,
        "kept_rows": 0,
        "need_review_true": 0,
        "need_review_false": 0,
    }

    next_id = start_id
    for raw_text, source_tag in stacked:
        cleaned = clean_text(raw_text)
        if not is_valid_utterance(cleaned):
            stats["dropped_invalid"] += 1
            continue

        dedup_key = cleaned.casefold()
        if dedup_key in seen:
            stats["dropped_duplicate"] += 1
            continue
        seen.add(dedup_key)

        if not is_relevant_domain(cleaned):
            stats["dropped_off_domain"] += 1
            continue

        intent, need_review = classify_intent(cleaned)
        output_rows.append(
            {
                "id": str(next_id),
                "text": cleaned,
                "intent": intent,
                "sumber_data": source_tag,
                "need_review": "true" if need_review else "false",
            }
        )
        next_id += 1
        stats["kept_rows"] += 1
        if need_review:
            stats["need_review_true"] += 1
        else:
            stats["need_review_false"] += 1

    return output_rows, stats


def write_csv(rows: list[dict[str, str]], output_path: Path) -> None:
    """Write cleaned and labeled rows to CSV matching the target schema."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["id", "text", "intent", "sumber_data", "need_review"]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    project_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Clean and label haryoaw/stif-indonesia for GoSaudagar."
    )
    parser.add_argument(
        "--raw-dir",
        type=Path,
        default=project_root / "data" / "raw",
        help="Directory to cache train/dev/test CSVs.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_root / "data" / "stif_indonesia_cleaned.csv",
        help="Output CSV path.",
    )
    parser.add_argument(
        "--start-id",
        type=int,
        default=DEFAULT_START_ID,
        help="Starting integer ID (default: 361).",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Re-download splits from HuggingFace even if cached locally.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pairs = fetch_splits(args.raw_dir, refresh=args.refresh)
    rows, stats = build_dataset(pairs, start_id=args.start_id)
    write_csv(rows, args.output)

    intent_counts: dict[str, int] = {}
    for row in rows:
        intent = row["intent"]
        intent_counts[intent] = intent_counts.get(intent, 0) + 1

    print(f"Wrote {len(rows)} rows to {args.output}")
    for key, val in stats.items():
        print(f"  {key}: {val}")
    print("Intent distribution:")
    for intent, count in sorted(intent_counts.items()):
        print(f"  {intent}: {count}")


if __name__ == "__main__":
    main()
