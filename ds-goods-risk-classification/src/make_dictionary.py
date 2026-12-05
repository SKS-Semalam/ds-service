"""Bangun data dictionary (CSV + Markdown) dari dataset sintetis."""
import os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from rules import RULE_REF

ROOT = os.path.join(os.path.dirname(__file__), "..")
df = pd.read_csv(os.path.join(ROOT, "data", "go_saudagar_barang_sintetis.csv"))

# (kelompok, deskripsi)
D = {
    "order_id": ("identitas", "ID order (GS-yymm-nomor). Satu order bisa berisi beberapa barang."),
    "item_line": ("identitas", "Nomor urut barang dalam order."),
    "tanggal_order": ("identitas", "Tanggal order masuk via WhatsApp (2025-01-01 s.d. 2026-11-30)."),
    "customer_id": ("identitas", "ID pelanggan anonim (CKR = penerima di Korea, CID = pembeli di Indonesia)."),
    "segmen_pelanggan": ("fitur", "pekerja_migran, pelajar, keluarga_diaspora, reseller (ID→KR); pembeli_personal, penggemar_kpop, reseller (KR→ID)."),
    "arah_pengiriman": ("fitur", "ID_KR = Indonesia→Korea; KR_ID = Korea→Indonesia."),
    "channel": ("fitur", "kurir_ekspres, pos_ems, kargo_konsolidasi. Menentukan aturan dangerous goods (pos paling ketat)."),
    "kota_asal": ("fitur", "Kota asal pengiriman."),
    "kota_tujuan": ("fitur", "Kota tujuan pengiriman."),
    "deskripsi_chat": ("fitur_teks", "Simulasi pesan WhatsApp pelanggan (bahasa informal, ada typo)."),
    "nama_barang": ("fitur_teks", "Nama barang hasil ekstraksi Gen AI (alias/slang, ±8% typo)."),
    "kategori": ("fitur", "Kategori hasil ekstraksi (14 kelas); ±5% sengaja salah untuk meniru error LLM."),
    "jumlah": ("fitur", "Kuantitas barang pada baris ini."),
    "satuan": ("fitur", "Satuan (pcs, pack, btl, bks, unit, ...)."),
    "harga_satuan_idr": ("fitur", "Harga per satuan (IDR)."),
    "nilai_total_idr": ("fitur", "jumlah × harga_satuan_idr."),
    "nilai_total_usd": ("fitur", "Nilai baris dalam USD (kurs asumsi 1 USD = Rp16.500)."),
    "nilai_total_krw": ("fitur", "Nilai baris dalam KRW (kurs asumsi 1 USD = ₩1.400)."),
    "berat_kg": ("fitur", "Estimasi berat total baris (kg)."),
    "bentuk_barang": ("fitur", "padat, cair, bubuk, aerosol."),
    "volume_total_ml": ("fitur", "Volume total cairan (ml); NaN = tidak disebut pelanggan (±25% barang cair)."),
    "kadar_alkohol_pct": ("fitur", "Kadar alkohol (%ABV); 0 = tidak beralkohol; NaN = tidak diketahui."),
    "mengandung_baterai": ("fitur", "tidak, ya_terpasang, ya_lepas, ya_disertakan, ya_alkaline, tidak_diketahui (±12% tidak diketahui, ±3% salah)."),
    "kapasitas_baterai_wh": ("fitur", "Kapasitas baterai (Wh); NaN bila tidak berbaterai atau tidak disebut."),
    "mengandung_daging": ("fitur", "tidak, ya_sapi, ya_babi, ya_ayam, tidak_diketahui (pangan saja; ±15% tidak diketahui, ±5% salah)."),
    "jenis_kemasan": ("fitur", "pabrikan_berlabel, rumahan, tidak_diketahui (pangan/kosmetik/jamu)."),
    "izin_edar": ("fitur", "ya, tidak, tidak_diketahui, tidak_relevan — izin edar BPOM/MFDS untuk kosmetik, suplemen, obat, jamu."),
    "tier_merek": ("fitur", "non_brand, premium, luxury."),
    "rasio_harga_vs_referensi": ("fitur", "harga_satuan ÷ harga referensi pasar; < 0,35 pada barang bermerek = indikasi palsu."),
    "jumlah_item_order": ("fitur_agregat", "Jumlah jenis barang dalam order."),
    "total_pcs_kosmetik_order": ("fitur_agregat", "Total pcs kosmetik dalam order (batas BPOM 20 pcs untuk KR→ID)."),
    "total_berat_pangan_order_kg": ("fitur_agregat", "Total berat pangan dalam order (batas 5 kg untuk KR→ID)."),
    "nilai_order_usd": ("fitur_agregat", "Total nilai order (USD)."),
    "melewati_de_minimis": ("fitur_agregat", "True bila nilai order > USD 150 (ID→KR, Korea) atau > FOB USD 3 (KR→ID, Indonesia)."),
    "estimasi_bea_pajak_idr": ("fitur_agregat", "Estimasi bea + PPN baris ini. Korea: 8% bea + 10% PPN (asumsi tarif umum). Indonesia: 7,5/15/25/0% bea + PPN 11% (PMK 96/2023 jo. 4/2025)."),
    "estimasi_ongkir_idr": ("fitur_agregat", "berat × tarif per kg channel (asumsi: kurir Rp185rb, EMS Rp125rb, kargo Rp80rb)."),
    "label_risiko": ("TARGET", "ALLOWED / RESTRICTED / PROHIBITED — dihitung rule engine src/rules.py dari atribut ground truth."),
    "alasan_risiko": ("penjelasan (leakage)", "Kode aturan yang terpicu, dipisah ';' (lihat tabel kode aturan). Kosong = ALLOWED."),
    "dasar_regulasi": ("penjelasan (leakage)", "Dasar regulasi dari 2 aturan terberat."),
    "status_pengiriman": ("pasca-kejadian (leakage)", "Simulasi hasil bea cukai: lolos, ditahan_pemeriksaan, dikembalikan, dimusnahkan."),
    "kerugian_idr": ("pasca-kejadian (leakage)", "Simulasi kerugian: dimusnahkan = nilai + ongkir; dikembalikan = 2×ongkir + Rp150rb; ditahan = Rp100rb + 10% nilai."),
    "kode_katalog": ("pasca-kejadian (leakage)", "Kode barang di src/catalog.py (hanya untuk analisis)."),
}

rows = []
for c in df.columns:
    g, desc = D[c]
    s = df[c]
    contoh = ", ".join(map(str, s.dropna().unique()[:4])) if (pd.api.types.is_string_dtype(s) or s.dtype == object or s.dtype == bool) else f"{s.min()} – {s.max()}"
    rows.append({"kolom": c, "kelompok": g, "tipe": str(s.dtype), "missing_%": round(s.isna().mean() * 100, 1),
                 "contoh_nilai": contoh[:90], "deskripsi": desc})
dd = pd.DataFrame(rows)
dd.to_csv(os.path.join(ROOT, "data", "data_dictionary.csv"), index=False)

md = ["# Data Dictionary — Dataset Sintetis Barang Kiriman Go Saudagar", "",
      f"File: `data/go_saudagar_barang_sintetis.csv` · {len(df):,} baris barang · {df.order_id.nunique():,} order · "
      f"{df.customer_id.nunique():,} pelanggan · periode {df.tanggal_order.min()} s.d. {df.tanggal_order.max()}.", "",
      "**Dataset ini sintetis.** Dibuat oleh `src/generate.py` (seed 2026) dari katalog `src/catalog.py`; label oleh "
      "`src/rules.py` berbasis laporan regulasi (Desember 2026). Kolom kelompok *leakage* tidak boleh dipakai sebagai fitur model.", "",
      "## Kolom", "", "| Kolom | Kelompok | Tipe | Missing % | Contoh | Deskripsi |", "|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| `{r['kolom']}` | {r['kelompok']} | {r['tipe']} | {r['missing_%']} | {r['contoh_nilai'].replace('|', '/')} | {r['deskripsi']} |")
md += ["", "## Distribusi label", "", df.label_risiko.value_counts().to_frame("baris").to_markdown(), "",
       "## Kode aturan (`alasan_risiko`)", "", "Aturan bertanda [ASUMSI] belum terverifikasi dari sumber primer.", "",
       "| Kode | Frekuensi | Dasar regulasi |", "|---|---|---|"]
freq = df.alasan_risiko.dropna().str.split(";").explode().value_counts()
for k, v in RULE_REF.items():
    md.append(f"| `{k}` | {int(freq.get(k, 0)):,} | {v} |")
open(os.path.join(ROOT, "data", "data_dictionary.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(dd[["kolom", "kelompok", "missing_%"]].to_string())
