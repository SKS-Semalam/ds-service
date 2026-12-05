# Dokumentasi Commit Sebelumnya: `ds-goods-risk-classification`

Dokumentasi teknis untuk commit awal di `ds-service`:

- **Commit Hash:** `5d9c5899e9229eec875803c7a09844572798b623`
- **Author:** `Angger-Raka <anggerrakasanjayapamungkas@gmail.com>`
- **Tanggal:** `Sat Dec 5 19:14:39 2026 +0700`
- **Pesan Commit:** `feat: add data science pipeline, EDA notebook, and risk classification model for Indonesia-Korea goods`
- **Direktori Proyek:** `ds-service/ds-goods-risk-classification/`

---

## 1. Ringkasan Tujuan

Pipeline Data Science & Machine Learning untuk layanan jastip dan pengiriman internasional **Go Saudagar** (koridor dua arah **Indonesia → Korea Selatan** `ID_KR` dan **Korea Selatan → Indonesia** `KR_ID`), yang mencakup:

1. **Generator Dataset Sintetis Berbasis Regulasi:** membuat `data/go_saudagar_barang_sintetis.csv` dengan `21.061` baris item barang (`7.406` order, `1.444` pelanggan, periode `1 Jan 2025` s.d. `30 Nov 2026`, `42` kolom) menggunakan katalog `±120` barang dan rule engine regulasi bea cukai/karantina/BPOM/IATA.
2. **Analisis Eksploratif (EDA):** notebook `Go_Saudagar_EDA_Risk_Model.ipynb` menjawab 8 pertanyaan bisnis dan menyimpan 10 visualisasi ke `images/`.
3. **Model Klasifikasi Risiko 3 Kelas:** memprediksi tingkat risiko barang (`ALLOWED`, `RESTRICTED`, `PROHIBITED`) dengan sistem hibrida (*guardrail* aturan pasti + model *HistGradientBoosting* + ambang probabilitas `PROHIBITED` `0,4`).

---

## 2. Struktur Komponen (`ds-goods-risk-classification/`)

| Komponen | Lokasi | Fungsi |
|---|---|---|
| Katalog barang | `src/catalog.py` | Mendefinisikan katalog barang jastip (`ITEMS`) beserta alias, kategori, arah (`ID_KR`/`KR_ID`/`BOTH`), kisaran harga/berat, dan atribut *ground truth*. |
| Rule engine | `src/rules.py` | Menentukan label regulasi (`ALLOWED`/`RESTRICTED`/`PROHIBITED`), `alasan_risiko`, dan pemetaan 56 kode aturan ke referensi regulasi (`RULE_REF`). |
| Generator data | `src/generate.py` | Menghasilkan `data/go_saudagar_barang_sintetis.csv` (`SEED = 2026`), simulasi musiman (Lebaran, 11.11/12.12), kurs asumsi, ongkir per channel, serta noise ekstraksi LLM. |
| Kamus data | `src/make_dictionary.py` | Menghasilkan `data/data_dictionary.csv` dan `data/data_dictionary.md`. |
| Notebook & builder | `Go_Saudagar_EDA_Risk_Model.ipynb`, `tools/notebook_source.py`, `tools/nbrun.py` | Sumber notebook format *percent-cell* dan skrip eksekusi notebook tanpa Jupyter. |
| Model tersimpan | `model/risk_model.joblib` | Artefak model terlatih (`scikit-learn==1.9.1`). |
| Riset regulasi | `docs/laporan_regulasi_indonesia_korea.md`, `docs/research_notes/*.md` | Laporan regulasi impor Korea, impor Indonesia, serta ekspor & *Dangerous Goods* (DG). |
| Visualisasi | `images/01_label_per_arah.png` – `images/10_feature_importance.png` | 10 grafik EDA, confusion matrix, dan feature importance. |

---

## 3. Spesifikasi Dataset & Aturan Pelabelan

- **Sebaran arah:** `ID→KR` `12.536` baris; `KR→ID` `8.525` baris.
- **Distribusi label:** `ALLOWED` `48,8%` · `RESTRICTED` `35,3%` · `PROHIBITED` `15,9%`.
- **Lapisan pelabelan (`src/rules.py`):** label akhir mengambil tingkat risiko terberat dari tiga lapisan:
  1. **Komposisi barang:** daging sapi/babi, produk segar/olahan, bahan obat terlarang, baterai lithium, cairan mudah terbakar, barang palsu/senjata/CITES.
  2. **Kuantitas & nilai terhadap batas pribadi:** misalnya batas de minimis Korea `USD 150`, Indonesia `FOB USD 3` / `USD 1.500`, batas suplemen/obat Korea `6 botol`, batas BPOM Indonesia `20 pcs` kosmetik / `5 pcs` suplemen / `5 kg` pangan.
  3. **Channel pengiriman:** `pos_ems` memperlakukan barang berbahaya (*Dangerous Goods* seperti parfum, aerosol, gadget berbaterai) lebih ketat dibanding `kurir_ekspres` / `kargo_konsolidasi`.
- **Kolom *leakage*:** `alasan_risiko`, `dasar_regulasi`, `status_pengiriman`, `kerugian_idr`, dan `kode_katalog` hanya digunakan untuk analisis EDA dan tidak dijadikan fitur latih model.

---

## 4. Evaluasi Sistem Prediksi Risiko

Validasi memakai *time-based split* (latih `Jan 2025–Jun 2026`, uji `Jul–Nov 2026`, `4.986` baris uji) ditambah `5-fold CV` pada data latih:

| Model | macro-F1 | Recall `PROHIBITED` | Precision `PROHIBITED` |
|---|---|---|---|
| Baseline mayoritas | `0,220` | `0,000` | `–` |
| Logistic Regression | `0,918` | `0,969` | `0,927` |
| Random Forest | `0,961` | `0,959` | `0,964` |
| HistGradientBoosting | `0,977` | `0,975` | `0,979` |
| **Hibrida (guardrail + HGB + ambang 0,4)** | **`0,976`** | **`0,978`** | **`0,974`** |

Fungsi inferensi `predict_risk(item_json)` di notebook mengembalikan JSON berisi `label_risiko`, `probabilitas`, `skor_risiko`, `guardrail_terpicu`, dan `aksi_disarankan` yang siap dibungkus ke endpoint `/predict`.

---

## 5. Cara Menjalankan Ulang

```bash
cd ds-service/ds-goods-risk-classification
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python3 src/generate.py
python3 src/make_dictionary.py
python3 tools/nbrun.py tools/notebook_source.py Go_Saudagar_EDA_Risk_Model.ipynb
```

> **Catatan lingkungan:** `requirements.txt` menargetkan Python `3.13`, `pandas==3.0.5`, `numpy==2.5.3`, `scikit-learn==1.9.1`, `matplotlib==3.11.2`, `seaborn==0.13.2`, dan `joblib==1.6.0`. Memuat `model/risk_model.joblib` pada versi `scikit-learn` berbeda dapat gagal sehingga disarankan membangun ulang model melalui notebook.
