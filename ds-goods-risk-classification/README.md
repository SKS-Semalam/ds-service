# Go Saudagar: Dataset Sintetis, EDA & Sistem Prediksi Risiko Barang Kiriman (Indonesia ⇄ Korea)

Bagian **Data Science & Machine Learning**, Capstone Asah 2026, tim **A26-CS043** (UMKM: Go Saudagar, layanan jastip dan pengiriman internasional).

Proyek ini menyediakan tiga hal:
1. **Dataset sintetis** barang kiriman jastip dua arah (Indonesia → Korea dan Korea → Indonesia). Label risikonya diturunkan dari regulasi bea cukai, karantina, BPOM/MFDS, pos, dan IATA.
2. **EDA mendalam** dengan 8 pertanyaan bisnis dan rekomendasi yang bisa langsung dijalankan.
3. **Sistem prediksi risiko** 3 kelas: `ALLOWED` / `RESTRICTED` / `PROHIBITED`. Empat model dibandingkan, lalu dipakai sistem hibrida (aturan pasti + ML). Hasil prediksinya diberikan ke Back-End sebelum data masuk dasbor admin.

> ⚠️ **Dataset ini SINTETIS.** Hanya **aturan pelabelan** yang bersumber dari regulasi (lihat [Referensi](#9-referensi-regulasi)). Order, harga, pelanggan, musim, dan status bea cukai dibuat dengan asumsi (lihat [Kejelasan data](#3-kejelasan-data-apa-yang-bersumber-dan-apa-yang-asumsi)). Pakai angka EDA sebagai gambaran pola, **bukan** fakta pasar Go Saudagar.

---

## 1. Struktur repository

```
go-saudagar-risk-prediction/
├── README.md
├── requirements.txt
├── .gitignore
├── Go_Saudagar_EDA_Risk_Model.ipynb      # notebook utama (sudah dijalankan, output tersimpan)
├── data/
│   ├── go_saudagar_barang_sintetis.csv   # 21.061 baris barang, 7.406 order
│   ├── data_dictionary.md                # kamus data + kode aturan + dasar regulasi
│   └── data_dictionary.csv
├── src/
│   ├── catalog.py                        # katalog ±120 barang jastip + atribut ground truth
│   ├── rules.py                          # rule engine pelabelan (tiap aturan → dasar regulasi)
│   ├── generate.py                       # generator dataset (seed 2026, reproducible)
│   └── make_dictionary.py                # pembuat kamus data
├── model/
│   └── risk_model.joblib                 # model final (HistGradientBoosting) + ambang PROHIBITED
├── images/                               # grafik EDA & evaluasi model (dipakai README)
├── docs/
│   ├── laporan_regulasi_indonesia_korea.md   # laporan riset regulasi (dasar pelabelan)
│   └── research_notes/                       # catatan riset mentah per topik (bahasa Inggris)
│       ├── catatan_impor_korea.md
│       ├── catatan_impor_indonesia.md
│       └── catatan_dg_dan_ekspor.md
└── tools/
    ├── notebook_source.py                # sumber notebook (format percent-cell)
    └── nbrun.py                          # executor notebook tanpa Jupyter
```

## 2. Cara menjalankan

```bash
git clone <url-repo-ini>
cd go-saudagar-risk-prediction
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python src/generate.py          # 1) buat ulang dataset  → data/go_saudagar_barang_sintetis.csv
python src/make_dictionary.py   # 2) buat ulang kamus data
jupyter notebook Go_Saudagar_EDA_Risk_Model.ipynb   # 3) Run All (pip install notebook bila perlu)
```

Notebook dijalankan dari **root repo** karena memakai path relatif `data/`, `src/`, dan `model/`. Kalau `xgboost` terpasang, notebook otomatis memakai XGBoost. Kalau tidak, notebook memakai `HistGradientBoostingClassifier` dari scikit-learn. `model/risk_model.joblib` dibuat dengan scikit-learn 1.9.1. Versi lain bisa gagal memuatnya; jalankan ulang notebook untuk membuat model baru.

Opsional, untuk membangun ulang notebook tanpa Jupyter: `python tools/nbrun.py tools/notebook_source.py Go_Saudagar_EDA_Risk_Model.ipynb`.

---

## 3. Kejelasan data: apa yang bersumber dan apa yang asumsi

| Komponen data | Asal | Status |
|---|---|---|
| Label `ALLOWED/RESTRICTED/PROHIBITED`, `alasan_risiko`, `dasar_regulasi` | Regulasi → `src/rules.py` | ✅ **Bersumber** (sebagian kecil `[ASUMSI]`, lihat §8) |
| Ambang & batas: USD 150 (Korea), FOB USD 3 & USD 1.500 (Indonesia), 6 botol suplemen/obat (Korea), 20 pcs kosmetik / 5 pcs suplemen / 5 kg pangan (Indonesia), tarif bea 7,5/15/25/0%, PPN efektif 11% | Regulasi | ✅ Bersumber |
| Aturan barang berbahaya: power bank, baterai, parfum, aerosol, alkohol, beda kurir vs EMS | IATA/ICAO/UPU, DHL, Korea Post | ✅ Bersumber (beberapa angka IATA dari ringkasan sekunder) |
| Daftar ±120 barang (rendang, mi instan, skincare, album K-pop, dll.) | Disusun tim dari barang jastip umum + barang yang disebut regulasi | 🟡 Wajar, bukan katalog riil Go Saudagar |
| Harga, berat, jumlah per barang | Perkiraan kisaran pasar | 🟠 Asumsi |
| Kurs (Rp16.500/USD, ₩1.400/USD), ongkir/kg (kurir Rp185rb, EMS Rp125rb, kargo Rp80rb), bea Korea 8% + PPN 10% | Asumsi | 🟠 Asumsi, ganti dengan angka riil |
| Tanggal Lebaran 2025 (31 Mar) & 2026 (20 Mar) | Kalender | ✅ Benar |
| Pola musiman (Lebaran ×2,1, 11.11/12.12 ×2,2, sale beauty ×1,6, akhir pekan +15%), tren +2,8%/bulan | Ditentukan di generator | 🔴 Simulasi |
| Segmen pelanggan, kota, porsi reseller | Ditentukan di generator | 🔴 Simulasi |
| Noise ekstraksi AI (typo 8%, kategori salah 5%, info daging/baterai tidak diketahui 12–15%) | Ditentukan di generator, meniru error LLM | 🔴 Simulasi |
| Peluang barang palsu (10% barang mewah, 4% premium) & bahan terlarang (mis. 45% jamu pelangsing, 40% krim pemutih) | Ditentukan di generator | 🔴 Simulasi |
| `status_pengiriman` & `kerugian_idr` (mis. barang PROHIBITED: 55% dimusnahkan, 33% dikembalikan) | Ditentukan di generator | 🔴 Simulasi, **jangan dikutip sebagai fakta** |

**Kolom leakage**: `alasan_risiko`, `dasar_regulasi`, `status_pengiriman`, `kerugian_idr`, `kode_katalog` hanya untuk analisis. Kolom-kolom ini **tidak boleh** jadi fitur model.

## 4. Cara label dibuat (ringkas)

Label akhir = **tingkat terberat** dari semua aturan yang terpicu, dengan tiga lapisan yang dicek:

1. **Komposisi barang**: mengandung sapi/babi, segar atau olahan, bahan obat terlarang, jenis baterai, cairan mudah terbakar.
2. **Jumlah vs batas pribadi**: lewat batas → `RESTRICTED` (indikasi jastip/komersial).
3. **Channel**: EMS/pos lebih ketat daripada kurir/kargo untuk barang berbahaya (DG).

Contoh: rendang sapi ke Korea → `PROHIBITED`. Rendang ayam retort → `RESTRICTED`. Parfum lewat kurir → `RESTRICTED`, lewat EMS → `PROHIBITED`. Kosmetik Korea ≤20 pcs → `ALLOWED`, >20 pcs → `RESTRICTED`. Power bank → `PROHIBITED` di semua channel. Daftar lengkap 56 kode aturan ada di [`data/data_dictionary.md`](data/data_dictionary.md). Matriks per barang ada di [laporan regulasi](docs/laporan_regulasi_indonesia_korea.md).

---

## 5. Ringkasan dataset

| Item | Nilai |
|---|---|
| Baris barang / order / pelanggan | 21.061 / 7.406 / 1.444 |
| Periode | 1 Jan 2025 s.d. 30 Nov 2026 |
| Arah | ID→KR 12.536 baris · KR→ID 8.525 baris |
| Label | ALLOWED 48,8% · RESTRICTED 35,3% · PROHIBITED 15,9% |
| Kolom | 42 (identitas, fitur intake, fitur agregat order, target, kolom leakage) |

## 6. Hasil EDA & insight

> Angka di bawah berasal dari data sintetis. Yang dipakai adalah **polanya**. Ukur ulang dengan data riil.

**Q1. Komposisi risiko per arah.** ±80% order ID→KR dan ±70% order KR→ID memuat ≥1 barang berisiko.
![Label per arah](images/01_label_per_arah.png)

**Q2. Pemicu risiko (Pareto).** Indikasi komersial, produk daging sapi/babi ke Korea, dan kosmetik >20 pcs ke Indonesia paling dominan.
![Pareto](images/02_pareto_aturan_barang.png)

**Q3. Kerugian.** Barang RESTRICTED menyumbang kerugian setara PROHIBITED (50% vs 49%).
![Kerugian per barang](images/03_kerugian_per_barang.png)

**Q4. Channel.** Barang DG (parfum, minyak kayu putih, gadget, aerosol) lewat EMS berubah dari RESTRICTED menjadi PROHIBITED.
![Channel](images/04_channel_dg.png)

**Q5. Konsentrasi pelanggan.** 10% pelanggan menyumbang ±71% kerugian. Kerugian per order reseller 3–6× segmen lain.
![Konsentrasi](images/05_konsentrasi_kerugian.png)

**Q6. Musiman.** Order ID→KR ±2× menjelang Lebaran. Barang PROHIBITED teratas saat itu: rendang sapi, abon, dendeng, mi instan berbumbu daging.
![Musiman](images/06_musiman.png)

**Q7. Ambang bea.** ±18% order ID→KR melewati USD 150, sehingga seluruh nilainya kena bea + PPN Korea. Hampir semua order KR→ID melewati FOB USD 3.
![De minimis](images/07_de_minimis.png)

**Q8. Sinyal barang palsu.** Rasio harga ÷ harga referensi < 0,35 menangkap semua barang palsu (recall 1,00, precision 0,67).
![Rasio harga](images/08_rasio_harga_palsu.png)

### Rekomendasi
| Insight | Aksi | Pemilik |
|---|---|---|
| Risiko ada di hampir semua order | Validasi risiko per barang di dasbor; barang PROHIBITED diblok dari ekspor manifes | FE + DS |
| Daging = pemicu PROHIBITED #1 ke Korea, puncak saat Lebaran | Kampanye chatbot "Kirim Lebaran Aman" 5 minggu sebelum Lebaran + tawarkan alternatif | AI Eng |
| RESTRICTED = setengah kerugian | Peringatan batas kuantitas saat order. Order di atas batas diarahkan ke jalur impor komersial berdokumen, **bukan** dipecah ke beberapa paket (bea cukai Korea bisa menggabungkan paket) | AI Eng + Admin |
| EMS mengubah DG menjadi PROHIBITED | Routing otomatis: cairan mudah terbakar, aerosol, dan gadget berbaterai tidak boleh lewat EMS | BE |
| Reseller & repeat offender | Verifikasi dokumen reseller, watchlist pelanggan berisiko di dasbor | DS + FE |
| Puncak akhir pekan & kampanye | Atur jadwal admin dan kuota API Gemini | Admin + AI Eng |
| Bea di atas ambang | Kalkulator estimasi bea/pajak di chatbot | AI Eng + BE |
| Harga tidak wajar | Red-flag "harga di bawah wajar" untuk barang bermerek | DS + FE |

---

## 7. Sistem prediksi risiko

- **Fitur:** hanya data saat intake (nama barang TF-IDF char n-gram, kategori, jumlah, nilai, berat, baterai, daging, kemasan, izin edar, channel, agregat order).
- **Validasi:** split berbasis waktu (latih Jan 2025–Jun 2026, uji Jul–Nov 2026) + 5-fold CV pada data latih.
- **Sistem hibrida:** guardrail aturan pasti (Wh > 100, alkohol > 70%, batas kuantitas per order, ambang nilai) + model ML + ambang probabilitas PROHIBITED 0,4. Ambang dipilih dengan matriks biaya bisnis pada data validasi Mei–Jun 2026.

| Model (uji Jul–Nov 2026, 4.986 baris) | macro-F1 | Recall PROHIBITED | Precision PROHIBITED |
|---|---|---|---|
| Baseline mayoritas | 0,220 | 0,000 | – |
| Logistic Regression | 0,918 | 0,969 | 0,927 |
| Random Forest | 0,961 | 0,959 | 0,964 |
| HistGradientBoosting | 0,977 | 0,975 | 0,979 |
| **Hibrida (guardrail + HGB + ambang 0,4)** | **0,976** | **0,978** | **0,974** |

Sistem hibrida punya biaya kesalahan rata-rata terendah (0,064 vs 0,068). Hanya 8 dari 775 barang PROHIBITED yang diprediksi ALLOWED.

![Confusion matrix](images/09_confusion_matrix.png)
![Feature importance](images/10_feature_importance.png)

**Inferensi.** Fungsi `predict_risk(item_json)` di notebook mengembalikan:
```json
{"label_risiko": "PROHIBITED", "probabilitas": {"ALLOWED": 0.0, "RESTRICTED": 0.0, "PROHIBITED": 1.0},
 "skor_risiko": 100.0, "guardrail_terpicu": null, "aksi_disarankan": "Tolak / eskalasi ke Admin WhatsApp"}
```
Fungsi ini siap dibungkus endpoint FastAPI `/predict`.

> **Catatan jujur:** skor setinggi ini adalah **batas atas**, karena label dibuat dari aturan yang sama dengan yang membentuk fitur. Pada data riil, skor akan lebih rendah. Simpan keputusan admin (Approve/Edit/Hapus) sebagai label nyata, lalu latih ulang.

---

## 8. Keterbatasan & aturan yang belum terverifikasi

| Area | Perlakuan di dataset |
|---|---|
| Produk perikanan ke Korea (kerupuk udang, terasi, ikan asin): status MFDS/NFQS belum terverifikasi | `RESTRICTED` konservatif. Ini membuat kerupuk udang jadi barang berisiko #1, **prioritas verifikasi** |
| Halaman resmi barang terlarang Korea Post tidak bisa diakses | Memakai ringkasan forwarder (Yugacrew, channel.io) |
| Teks penuh IATA DGR 2026 berbayar | Memakai ringkasan Lion/Labelmaster. Batas 100 Wh & alkohol >70% dari pengetahuan umum |
| Batas BPOM 5 pcs suplemen / 5 kg pangan baru terkonfirmasi untuk penumpang, belum untuk barang kiriman | Tetap dipakai sebagai batas |
| Alkohol, rokok, dan vape dalam barang kiriman ke Indonesia | Alkohol/rokok `RESTRICTED` (cukai), vape `PROHIBITED` |
| Gaharu, sarang walet, kratom di Korea | Gaharu/walet `RESTRICTED` (walet `PROHIBITED` via EMS), kratom `PROHIBITED` |
| Batas resmi pemakaian pribadi Korea (자가사용 인정기준) tidak berhasil diambil | Memakai 6 botol (suplemen/obat) + indikasi komersial = 2× jumlah wajar |
| Pisau ke Indonesia, kimchi segar | `PROHIBITED` / `RESTRICTED` konservatif |

Detail lengkap ada di bagian *Keterbatasan* pada [`docs/laporan_regulasi_indonesia_korea.md`](docs/laporan_regulasi_indonesia_korea.md). Regulasi bisa berubah, jadi perbarui `src/rules.py` lalu regenerasi data.

---

## 9. Referensi regulasi

Riset dilakukan 3 Desember 2026. Kolom **Dipakai untuk** menunjukkan kode aturan di `src/rules.py`. Jenis: **R** = sumber resmi pemerintah/lembaga, **S** = sekunder (media, firma hukum, forwarder).

### 9.1 Korea Selatan — impor ke Korea
| Sumber | Jenis | Dipakai untuk |
|---|---|---|
| [Korea Customs Service — Express cargo clearance](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733) | R | De minimis USD 150, list/simplified/general clearance, `KR_VALUE_2000` |
| [Korea Customs Service — FAQ](https://www.customs.go.kr/kcs/ad/crmcc/selectFaqListPage.do?cnslRlmCd=1&mi=2885) | R | Batas suplemen/obat 6 botol (`KR_SUPPL_QTY`, `KR_MED_QTY`) |
| [korea.kr — KCS, 8 Jan 2026](https://m.korea.kr/news/policyNewsView.do?newsId=148957712) | R | Batas pemakaian pribadi, USD 150 vs USD 200 (AS) |
| [korea.kr — siaran pers 19 Nov 2026](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156789959) | R | Bahan berbahaya produk luar negeri (`KR_BANNED_INGREDIENT`) |
| [Korea Post EMS — karantina hewan/tumbuhan](https://ems.epost.go.kr/front.Info_07.postal) | R | Larangan daging, mi berbumbu daging, telur, buah segar (`KR_MEAT_BEEF_PORK`, `KR_NOODLE_MEAT`, `KR_EGG`, `KR_FRESH_PRODUCE`) |
| [Food Safety Korea — daftar pangan berbahaya beli langsung luar negeri](https://www.foodsafetykorea.go.kr/portal/fooddanger/foodDirectImportView.do) | R | `KR_BANNED_INGREDIENT`, jamu BKO/pelangsing |
| [Dailypharm, 25 Jul 2025](https://m.dailypharm.com/user/news/3707) | S | Kratom (7-OH-mitragynine) psikotropika (`NARCOTIC`) |
| [조세금융신문, 21 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=205901) | S | Putusan Tax Tribunal suplemen "pribadi" = resale (`COMMERCIAL_QTY`) |
| [조세금융신문, 31 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=206127) | S | PCCC + nomor autentikasi mulai 15 Agu 2026 |
| [Taxwatch, 28 Aug 2026](https://www.taxwatch.co.kr/article/tax/2026/08/28/0001) | S | Prosedur barang suspek palsu (`COUNTERFEIT`) |
| [YTN, 23 Nov 2022](https://www.ytn.co.kr/_ln/0103_202211231648333692) | S | Alkohol via paket (1 botol, ≤1 L, ≤USD 150) |
| [뉴스토마토, 29 Mei 2019](https://newstomato.com/ReadNews.aspx?no=898480) | S | Denda produk babi negara ASF |
| [FedEx Korea import clearance guideline (2021)](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf) | S | Barang yang dikecualikan dari list clearance, PCCC |
| [Teahouse help — 통관 및 검역](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8) | S | Praktik karantina pangan paket |

### 9.2 Indonesia — impor ke Indonesia
| Sumber | Jenis | Dipakai untuk |
|---|---|---|
| [PMK 96/2023 — JDIH Kemenkeu](https://jdih.kemenkeu.go.id/dok/pmk-96-tahun-2023/overview) · [PDF](https://peraturan.go.id/files/permenkeu-no-96-tahun-2023.pdf) | R | De minimis FOB USD 3, rezim barang kiriman, `ID_VALUE_1500` |
| [PMK 4/2025 — JDIH Kemenkeu (PDF)](https://jdih.kemenkeu.go.id/api/download/10a0db67-f63f-43f3-a3c7-1fd0b91479f3/4%20Tahun%202025.pdf) | R | Tarif bea 7,5/15/25/0% (`estimasi_bea_pajak_idr`) |
| [Peraturan BPOM 28/2023 (PDF)](https://peraturan.go.id/files/peraturan-bpom-no-28-tahun-2023.pdf) | R | Batas suplemen 5 pcs, obat, pangan 5 kg (`ID_SUPPL_QTY`, `ID_MED_QTY`, `ID_FOOD_KG`) |
| [BPOM — pengawasan kosmetik barang kiriman](https://www.pom.go.id/berita/LANGKAH-KOLABORASI-BADAN-POM-DALAM-RANGKA-OPTIMALISASI-PENGAWASAN-PEMASUKAN-KOSMETIK-MELALUI-BARANG-KIRIMAN) | R | Kosmetik maks 20 pcs (`ID_COSMETIC_QTY`) |
| [BPOM — kasus jastip milk bun 1 ton](https://www.pom.go.id/berita/jangan-asal-jastip-makanan-viral-1-ton-milk-bun-asal-thailand-dimusnahkan) | R | Jastip = komersial, pangan butuh izin edar |
| [BPOM & Barantin — pengawasan perbatasan](https://www.pom.go.id/berita/bpom-dan-barantin-sepakat-perkuat-pengawasan-sediaan-farmasi-dan-makanan-di-perbatasan) | R | Karantina + BPOM (`ID_MEAT_EXTRACT`, `ID_FRESH_KIMCHI`) |
| [Permendag 16/2025 — BPK](https://peraturan.bpk.go.id/Details/323106/permendag-no-16-tahun-2025) · [lampiran barang dibatasi (Kemenkeu PDF)](https://jdih.kemenkeu.go.id/api/download/f5addabb-8ce0-4dfd-95bc-8728af0f281a/BARANG%20YANG%20DIBATASI%20UNTUK%20DIIMPOR%20BERDASARKAN%20PERATURAN%20MENTERI%20PERDAGANGAN%20NOMOR%2016%20TAHUN%202025%20TENTANG%20KEBIJAKAN%20DAN%20PENGATURAN%20IMPOR%20SEBAGAIMANA%20TE.pdf) | R | Lartas impor (`ID_CLOTH_QTY`) |
| [Permendag 24/2025 — BPK](https://peraturan.bpk.go.id/Details/330412/permendag-no-24-tahun-2025) · [Permendag 47/2025 (PDF)](https://www.peraturan.go.id/filespengundangan/permendag-no-47-tahun-2025.pdf) | R | Larangan pakaian bekas (`USED_CLOTHING`) |
| [Hukumonline — Permendag 36/2023](https://www.hukumonline.com/berita/a/daftar-pembatasan-barang-bawaan-dari-luar-negeri-dalam-permendag-36-2023-lt65f7e6ea12fba) · [Detik Finance](https://finance.detik.com/berita-ekonomi-bisnis/d-7273594/daftar-19-barang-bawaan-dari-luar-negeri-yang-dibatasi-beras-hingga-pembalut) | S | Batas 2 sepatu/2 tas, dipakai sebagai indikator komersial (`ID_SHOE_BAG_QTY`) |
| [DDTCNews, 26 Mei 2024](https://news.ddtc.co.id/berita/nasional/1802859/batasan-impor-barang-kiriman-pribadi-dihapus-tapi-djbc-ingatkan-ini) · [Kompas.id, 30 Apr 2024](https://www.kompas.id/baca/english/2024/04/30/en-barang-kiriman-pekerja-migran-dan-bawaan-penumpang-tidak-lagi-dibatasi) | S | Permendag 8/2024 (pembatasan kiriman pribadi dihapus) |
| [Bisnis, 30 Jun 2025](https://ekonomi.bisnis.com/read/20250630/12/1888955/permendag-82024-resmi-dicabut-ini-9-aturan-penggantinya) | S | Permendag 8/2024 dicabut, diganti Permendag 16–24/2025 |
| [Ortax, 10 Mar 2025](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya) · [Bisnis, 25 Feb 2025](https://ekonomi.bisnis.com/read/20250225/259/1842547/kemenkeu-sederhanakan-tarif-bea-masuk-barang-kiriman-buku-hingga-komestik) | S | Penjelasan tarif PMK 4/2025 |
| [DDTCNews, 22 Sep 2025](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya) · [Bisnis 2022 — IMEI](https://ekonomi.bisnis.com/read/20221124/259/1601718/perbedaan-daftar-imei-via-bea-cukai-kemenperin-dan-operator-seluler) | S | Registrasi IMEI ponsel (`ID_IMEI`) |
| [DDTCNews, 6 Apr 2026](https://news.ddtc.co.id/berita/nasional/1818507/djbc-penumpang-hanya-boleh-bawa-minol-1-liter-dari-luar-negeri) · [Kontan](https://nasional.kontan.co.id/news/jangan-salah-lagi-simak-aturan-terbaru-bea-cukai-soal-barang-bawaan-penumpang) · [Bisnis, 4 Jun 2025](https://ekonomi.bisnis.com/read/20250604/9/1882406/tarif-bea-masuk-barang-bawaan-penumpang-ditetapkan-rata-10-ini-alasannya) | S | Barang kena cukai, PMK 34/2025 jastip penumpang (`ID_EXCISE`) |
| [DDTCNews, Okt 2024](https://news.ddtc.co.id/berita/nasional/1806003/penumpang-bawa-obat-dan-makanan-dari-luar-negeri-begini-ketentuannya) | S | Batas obat & makanan pribadi |
| [CNBC Indonesia, 4 Feb 2026](https://www.cnbcindonesia.com/news/20260204143133-4-708153/ri-banjir-thrifting-ilegal-negara-sita-baju-bekas-impor-rp248-miliar/amp) · [Bisnis, 2 Nov 2025](https://ekonomi.bisnis.com/read/20251102/12/1925330/kemendag-impor-pakaian-bekas-ilegal-diduga-berasal-dari-korea-jepang-china/1) | S | Penindakan pakaian bekas asal Korea |
| [Metro TV — karantina Kepri](https://www.metrotvnews.com/read/NLMCJ57Y-karantina-kepri-tolak-impor-88-ton-sayuran-asin-asal-tiongkok) | S | Penegakan karantina pangan fermentasi |
| [DHL — Indonesia prohibited & restricted items](https://www.dhl.com/discover/id-id/e-commerce-advice/e-commerce-best-practice/customs-clearance-guide-indonesia-prohibited-restricted-items) | S | Pisau, senjata, palsu, uang tunai (`WEAPON_ID`, `KITCHEN_KNIFE_ID`, `CASH_GOLD`) |

### 9.3 Ekspor Indonesia & barang berbahaya (udara/pos)
| Sumber | Jenis | Dipakai untuk |
|---|---|---|
| [Permendag 6/2026 (PDF)](https://peraturan.go.id/files/permendag-no-6-tahun-2026.pdf) | R | Larangan ekspor rotan mentah, kratom kasar, benda antik (`EXPORT_BAN`, `ANTIQUE`) |
| [Kepmendag 1522/2026 — DDTC](https://perpajakan.ddtc.co.id/en/legal-resource/central-tax-regulations/keputusan-menteri-perdagangan-1522-tahun-2026) | S (teks regulasi) | Kuota ekspor kratom |
| [ICAO — aturan power bank, 28 Mar 2026](https://www.icao.int/news/new-power-bank-restrictions-will-safeguard-international-aviation?pubDate=20260328) | R | Power bank (`DG_BATT_STANDALONE`) |
| [IATA — guidance to operators: power banks (PDF)](https://www.iata.org/contentassets/90f8038b0eea42069554b2f4530f49ea/guidance-to-operators---power-banks.pdf) | R | Power bank & baterai lithium |
| [UPU — Dangerous Goods](https://www.upu.int/en/Universal-Postal-Union/Outreach-Campaigns/Dangerous-Goods) | R | Larangan DG di pos: parfum, aerosol, baterai (aturan berbasis `pos_ems`) |
| [Lion — What's new in 2026 IATA DGR](https://www.lion.com/lion-news/august-2025/what-s-new-in-the-2026-iata-dgr) · [Lithium SoC 2026 cheat sheet](https://www.lion.com/getmedia/34a1639d-f193-4c04-90b2-acc50fb051af/Cheat-Sheet-012-Lithium_SOC_2026.pdf) | S | SoC ≤30% sejak 1 Jan 2026 (`DG_BATT_PACKED`, `DG_BATT_INSTALLED`) |
| [DHL Indonesia — lithium batteries DG checklist](https://www.dhl.com/discover/en-id/logistics-advice/essential-guides/lithium-batteries-dangerous-goods-checklist) · [restricted items guide](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide) | S | Parfum UN1266 (`DG_FLAMMABLE_LIQ`), aerosol (`DG_AEROSOL`), baterai |
| [Yugacrew — ePost EMS prohibited items](https://www.yugacrew.com/crewletter/epost-ems-how-to-send-prohibited-items) | S | Korea Post: tanpa baterai isi ulang, semprotan, parfum; makanan rumahan (`KR_HOMEMADE_FOOD`) |
| [DK Help Center — prohibited/restricted items](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6) | S | Batas item berbaterai per paket (`BATT_ITEM_QTY`) |
| [Selular.ID — syarat ekspor via Pos Indonesia, Jul 2026](https://selular.id/2026/07/ini-syarat-ekspor-barang-lewat-layanan-pos-indonesia/) | S | Larangan Pos Indonesia (narkotika, senjata, mudah terbakar, uang) |
| [Luther Law Firm — Indonesia export controls](https://www.luther-lawfirm.com/newsroom/newsletter/detail/indonesia-recalibrates-export-controls-and-advances-digital-licensing-reform) · [CNN Indonesia — Permendag 12/2026](https://www.cnnindonesia.com/ekonomi/20260506093513-97-1355584/perkuat-kontrol-ekspor-kemendag-terbitkan-permendag-no-12-tahun-2026) · [CNBC Indonesia, Mei 2026](https://www.cnbcindonesia.com/news/20260504210801-4-732173/muncul-aturan-baru-izin-ekspor-bisa-dicabut-dibekukan-ada-beras-ikan) | S | Perizinan ekspor 2026, sarang walet (`KR_BIRDNEST`) |
| [Tempo, 9 Sep 2024](https://en.tempo.co/read/1914245/indonesia-implements-regulations-for-kratom-export-trade) · [Seasia, 20 Jun 2026](https://seasia.co/2026/06/20/why-indonesia-exports-tons-of-kratom-despite-the-domestic-ban) | S | Kebijakan ekspor kratom |

Daftar lengkap (termasuk sumber pendukung lain) dan kutipan per temuan ada di [`docs/laporan_regulasi_indonesia_korea.md`](docs/laporan_regulasi_indonesia_korea.md).

---

*Dataset, label, dan model dibuat untuk keperluan edukasi Capstone. Ini bukan nasihat hukum atau kepabeanan. Konfirmasi ke Bea Cukai, BPOM, Karantina, atau forwarder sebelum dipakai untuk keputusan operasional.*
