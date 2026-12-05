# Go Saudagar: Pembersihan & Pelabelan Dataset Intent Chat Pelanggan (`stif-indonesia`)

Pipeline pra-pemrosesan dan pelabelan berbasis aturan (*Exact Labeling Rubric*) untuk mengonversi dataset publik Bahasa Indonesia [`haryoaw/stif-indonesia`](https://huggingface.co/datasets/haryoaw/stif-indonesia) agar selaras dengan skema 6 intent Go Saudagar.

---

## 1. Struktur Folder

```text
ds-intent-classification/
├── README.md
├── .gitignore
├── code/
│   ├── prepare_stif_dataset.py        # Skrip unduh, gabung, bersih, filter domain & pelabelan
│   └── test_prepare_stif_dataset.py   # Unit test (unittest)
└── data/
    ├── raw/                           # Cache split asli HuggingFace (train, dev, test)
    │   ├── train.csv                  # 1.922 pasangan informal/formal
    │   ├── dev.csv                    # 214 pasangan informal/formal
    │   └── test.csv                   # 363 pasangan informal/formal
    └── stif_indonesia_cleaned.csv     # 1.821 baris bersih siap pakai + flag need_review
```

## 2. Cara Menjalankan

Skrip hanya memakai **Python 3 standard library** (tanpa dependensi eksternal).

```bash
cd ds-intent-classification
python3 code/prepare_stif_dataset.py
python3 -m unittest discover -s code -p "test_*.py" -v
```

Untuk mengunduh ulang split mentah dari HuggingFace:

```bash
python3 code/prepare_stif_dataset.py --refresh
```

## 3. Ringkasan Skema & Hasil

- **Kolom output:** `id,text,intent,sumber_data,need_review` (`id` dimulai dari `361` agar tidak bentrok dengan `dataset_intent.csv`).
- **`sumber_data`:** `stif_indonesia_informal` dan `stif_indonesia_formal` (kedua gaya ditumpuk sebagai baris terpisah lalu dievaluasi secara independen).
- **Filter domain:** membuang noise multi-pembicara, teks < 8 karakter, duplikat, serta topik telko/perbankan/ride-hailing; mempertahankan logistik/pengiriman & CS umum (`1.821` dari `4.998` kandidat).
- **Distribusi label:** `escalation` (`592`), `faq` (`444`), `other` (`197`), `out_of_context` (`588`, dengan `need_review=true`), `order` (`0`), `greeting` (`0`).

Dokumentasi lengkap tersedia di [../docs/ds_intent_classification.md](../docs/ds_intent_classification.md).
