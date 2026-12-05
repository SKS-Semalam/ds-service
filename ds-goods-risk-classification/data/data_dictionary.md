# Data Dictionary — Dataset Sintetis Barang Kiriman Go Saudagar

File: `data/go_saudagar_barang_sintetis.csv` · 21,061 baris barang · 7,406 order · 1,444 pelanggan · periode 2025-01-01 s.d. 2026-11-30.

**Dataset ini sintetis.** Dibuat oleh `src/generate.py` (seed 2026) dari katalog `src/catalog.py`; label oleh `src/rules.py` berbasis laporan regulasi (Desember 2026). Kolom kelompok *leakage* tidak boleh dipakai sebagai fitur model.

## Kolom

| Kolom | Kelompok | Tipe | Missing % | Contoh | Deskripsi |
|---|---|---|---|---|---|
| `order_id` | identitas | str | 0.0 | GS-2501-00001, GS-2501-00002, GS-2501-00003, GS-2501-00004 | ID order (GS-yymm-nomor). Satu order bisa berisi beberapa barang. |
| `item_line` | identitas | int64 | 0.0 | 1 – 9 | Nomor urut barang dalam order. |
| `tanggal_order` | identitas | str | 0.0 | 2025-01-01, 2025-01-02, 2025-01-03, 2025-01-04 | Tanggal order masuk via WhatsApp (2025-01-01 s.d. 2026-11-30). |
| `customer_id` | identitas | str | 0.0 | CKR0594, CKR0787, CKR0733, CKR0134 | ID pelanggan anonim (CKR = penerima di Korea, CID = pembeli di Indonesia). |
| `segmen_pelanggan` | fitur | str | 0.0 | pekerja_migran, keluarga_diaspora, reseller, pembeli_personal | pekerja_migran, pelajar, keluarga_diaspora, reseller (ID→KR); pembeli_personal, penggemar_kpop, reseller (KR→ID). |
| `arah_pengiriman` | fitur | str | 0.0 | ID_KR, KR_ID | ID_KR = Indonesia→Korea; KR_ID = Korea→Indonesia. |
| `channel` | fitur | str | 0.0 | kargo_konsolidasi, pos_ems, kurir_ekspres | kurir_ekspres, pos_ems, kargo_konsolidasi. Menentukan aturan dangerous goods (pos paling ketat). |
| `kota_asal` | fitur | str | 0.0 | Jakarta, Makassar, Malang, Busan | Kota asal pengiriman. |
| `kota_tujuan` | fitur | str | 0.0 | Ansan, Incheon, Daegu, Kendal | Kota tujuan pengiriman. |
| `deskripsi_chat` | fitur_teks | str | 0.0 | halo kak pesen beras pandan wangi 2 karung buat dijual lagi, halo kak mau titip rokok elek | Simulasi pesan WhatsApp pelanggan (bahasa informal, ada typo). |
| `nama_barang` | fitur_teks | str | 0.0 | beras pandan wangi, rokok elektrik, purik, snneakers | Nama barang hasil ekstraksi Gen AI (alias/slang, ±8% typo). |
| `kategori` | fitur | str | 0.0 | makanan_minuman, alkohol_tembakau, suplemen_obat, fashion | Kategori hasil ekstraksi (14 kelas); ±5% sengaja salah untuk meniru error LLM. |
| `jumlah` | fitur | int64 | 0.0 | 1 – 390 | Kuantitas barang pada baris ini. |
| `satuan` | fitur | str | 0.0 | karung, unit, pack, psg | Satuan (pcs, pack, btl, bks, unit, ...). |
| `harga_satuan_idr` | fitur | float64 | 0.0 | 3000.0 – 43246800.0 | Harga per satuan (IDR). |
| `nilai_total_idr` | fitur | int64 | 0.0 | 3300 – 421134000 | jumlah × harga_satuan_idr. |
| `nilai_total_usd` | fitur | float64 | 0.0 | 0.2 – 25523.27 | Nilai baris dalam USD (kurs asumsi 1 USD = Rp16.500). |
| `nilai_total_krw` | fitur | float64 | 0.0 | 300.0 – 35732600.0 | Nilai baris dalam KRW (kurs asumsi 1 USD = ₩1.400). |
| `berat_kg` | fitur | float64 | 0.0 | 0.02 – 72.98 | Estimasi berat total baris (kg). |
| `bentuk_barang` | fitur | str | 0.0 | padat, bubuk, cair, aerosol | padat, cair, bubuk, aerosol. |
| `volume_total_ml` | fitur | float64 | 2.7 | 0.0 – 9000.0 | Volume total cairan (ml); NaN = tidak disebut pelanggan (±25% barang cair). |
| `kadar_alkohol_pct` | fitur | float64 | 0.5 | 0.0 – 96.0 | Kadar alkohol (%ABV); 0 = tidak beralkohol; NaN = tidak diketahui. |
| `mengandung_baterai` | fitur | str | 0.0 | tidak_diketahui, ya_terpasang, tidak, ya_disertakan | tidak, ya_terpasang, ya_lepas, ya_disertakan, ya_alkaline, tidak_diketahui (±12% tidak diketahui, ±3% salah). |
| `kapasitas_baterai_wh` | fitur | float64 | 97.2 | 0.5 – 153.5 | Kapasitas baterai (Wh); NaN bila tidak berbaterai atau tidak disebut. |
| `mengandung_daging` | fitur | str | 0.0 | tidak_diketahui, tidak, ya_sapi, ya_ayam | tidak, ya_sapi, ya_babi, ya_ayam, tidak_diketahui (pangan saja; ±15% tidak diketahui, ±5% salah). |
| `jenis_kemasan` | fitur | str | 0.0 | pabrikan_berlabel, tidak_diketahui, rumahan | pabrikan_berlabel, rumahan, tidak_diketahui (pangan/kosmetik/jamu). |
| `izin_edar` | fitur | str | 0.0 | tidak_relevan, ya, tidak_diketahui, tidak | ya, tidak, tidak_diketahui, tidak_relevan — izin edar BPOM/MFDS untuk kosmetik, suplemen, obat, jamu. |
| `tier_merek` | fitur | str | 0.0 | non_brand, luxury, premium | non_brand, premium, luxury. |
| `rasio_harga_vs_referensi` | fitur | float64 | 0.0 | 0.083 – 6.192 | harga_satuan ÷ harga referensi pasar; < 0,35 pada barang bermerek = indikasi palsu. |
| `jumlah_item_order` | fitur_agregat | int64 | 0.0 | 1 – 9 | Jumlah jenis barang dalam order. |
| `total_pcs_kosmetik_order` | fitur_agregat | int64 | 0.0 | 0 – 168 | Total pcs kosmetik dalam order (batas BPOM 20 pcs untuk KR→ID). |
| `total_berat_pangan_order_kg` | fitur_agregat | float64 | 0.0 | 0.0 – 54.0 | Total berat pangan dalam order (batas 5 kg untuk KR→ID). |
| `nilai_order_usd` | fitur_agregat | float64 | 0.0 | 0.64 – 25664.68 | Total nilai order (USD). |
| `melewati_de_minimis` | fitur_agregat | bool | 0.0 | False, True | True bila nilai order > USD 150 (ID→KR, Korea) atau > FOB USD 3 (KR→ID, Indonesia). |
| `estimasi_bea_pajak_idr` | fitur_agregat | float64 | 0.0 | 0.0 – 92876500.0 | Estimasi bea + PPN baris ini. Korea: 8% bea + 10% PPN (asumsi tarif umum). Indonesia: 7,5/15/25/0% bea + PPN 11% (PMK 96/2023 jo. 4/2025). |
| `estimasi_ongkir_idr` | fitur_agregat | float64 | 0.0 | 1600.0 – 9253000.0 | berat × tarif per kg channel (asumsi: kurir Rp185rb, EMS Rp125rb, kargo Rp80rb). |
| `label_risiko` | TARGET | str | 0.0 | ALLOWED, PROHIBITED, RESTRICTED | ALLOWED / RESTRICTED / PROHIBITED — dihitung rule engine src/rules.py dari atribut ground truth. |
| `alasan_risiko` | penjelasan (leakage) | str | 48.8 | VAPE;DG_BATT_INSTALLED, NARCOTIC, KR_SEAFOOD_DRIED, COUNTERFEIT | Kode aturan yang terpicu, dipisah ';' (lihat tabel kode aturan). Kosong = ALLOWED. |
| `dasar_regulasi` | penjelasan (leakage) | str | 48.8 | Baterai + cairan nikotin; ditolak kurir/pos / IATA UN3481 PI 967 (maks 2/paket kurir); Kor | Dasar regulasi dari 2 aturan terberat. |
| `status_pengiriman` | pasca-kejadian (leakage) | str | 0.0 | lolos, dimusnahkan, dikembalikan, ditahan_pemeriksaan | Simulasi hasil bea cukai: lolos, ditahan_pemeriksaan, dikembalikan, dimusnahkan. |
| `kerugian_idr` | pasca-kejadian (leakage) | float64 | 0.0 | 0.0 – 213604000.0 | Simulasi kerugian: dimusnahkan = nilai + ongkir; dikembalikan = 2×ongkir + Rp150rb; ditahan = Rp100rb + 10% nilai. |
| `kode_katalog` | pasca-kejadian (leakage) | str | 0.0 | F030, K054, H008, K042 | Kode barang di src/catalog.py (hanya untuk analisis). |

## Distribusi label

| label_risiko   |   baris |
|:---------------|--------:|
| ALLOWED        |   10278 |
| RESTRICTED     |    7436 |
| PROHIBITED     |    3347 |

## Kode aturan (`alasan_risiko`)

Aturan bertanda [ASUMSI] belum terverifikasi dari sumber primer.

| Kode | Frekuensi | Dasar regulasi |
|---|---|---|
| `DG_BATT_STANDALONE` | 196 | IATA DGR UN3480 (PI 965); kurir & pos menolak power bank lepas |
| `DG_BATT_WH100` | 16 | IATA DGR: baterai Li-ion >100 Wh = DG penuh |
| `DG_BATT_INSTALLED` | 808 | IATA UN3481 PI 967 (maks 2/paket kurir); Korea Post EMS: tanpa baterai isi ulang |
| `DG_BATT_PACKED` | 60 | IATA UN3481 PI 966, SoC <=30% wajib sejak 1 Jan 2026 (DGR ed.67) |
| `DG_FLAMMABLE_LIQ` | 808 | IATA Kelas 3 UN1266 (Limited Quantity + SDS); dilarang di pos (UPU) |
| `DG_AEROSOL` | 261 | IATA Kelas 2 UN1950; pos: kaleng bertekanan dilarang |
| `DG_ALCOHOL_HIGH` | 20 | IATA: cairan alkohol >70% ABV dilarang di pesawat [ASUMSI tdk terverifikasi] |
| `DG_ALCOHOL_MID` | 163 | IATA Kelas 3 untuk >24% ABV; pos melarang |
| `DG_FORBIDDEN` | 75 | IATA Kelas 1/2.1 (kembang api, korek gas) - ditolak kurir & pos |
| `VAPE` | 145 | Baterai + cairan nikotin; ditolak kurir/pos |
| `NARCOTIC` | 36 | KR: 7-hidroksimitraginin (kratom) psikotropika, blokir sejak Jul 2025; ID: Permendag 6/2026 ekspor kratom |
| `CASH_GOLD` | 17 | UPU & kurir: uang tunai/emas batangan dilarang |
| `SEED_SOIL_LIVE` | 55 | KR Customs Act/APQA; ID UU 21/2019 karantina |
| `CITES_BANNED` | 6 | CITES / UU 5/1990 jo. UU 32/2024 (koral, satwa dilindungi) |
| `CITES_PERMIT` | 19 | CITES App. II - perlu SATS-LN (gaharu, kulit piton) |
| `EXPORT_BAN` | 5 | Permendag 6/2026 (rotan mentah dilarang ekspor) |
| `ANTIQUE` | 8 | Permendag 6/2026: benda cagar budaya/antik >=50 th dilarang ekspor |
| `WEAPON_BLADED_KR` | 43 | KR Customs Act Art.226: pedang/pisau besar perlu izin kepolisian |
| `WEAPON_ID` | 13 | ID: senjata, pisau, airsoft dilarang masuk barang kiriman |
| `KITCHEN_KNIFE_ID` | 50 | ID: pisau ditolak kurir (DHL ID) & Pos Indonesia |
| `BATT_ITEM_QTY` | 33 | Kurir: maks 2 item berbaterai per paket |
| `COUNTERFEIT` | 222 | KR & ID: barang palsu (HKI) dilarang |
| `USED_CLOTHING` | 41 | ID Permendag 47/2025 & 24/2025: pakaian bekas dilarang impor |
| `KR_MEAT_BEEF_PORK` | 1,368 | Korea Post/APQA: produk daging sapi/babi (termasuk retort, mi berbumbu daging) dilarang via pos |
| `KR_MEAT_CHICKEN` | 199 | APQA: produk unggas olahan/retort pabrikan <5 kg bersyarat karantina |
| `KR_NOODLE_MEAT` | 251 | Korea Post: mi instan berbumbu/ekstrak daging dilarang via pos |
| `KR_SEAFOOD` | 691 | Produk perikanan olahan: status MFDS/NFQS belum terverifikasi -> konservatif [ASUMSI] |
| `KR_EGG` | 76 | Korea Post/APQA: telur & produk telur dilarang |
| `KR_FRESH_PRODUCE` | 214 | APQA: buah/sayur segar (mangga, cabai, dll.) dilarang |
| `KR_SEAFOOD_DRIED` | 151 | Pemeriksaan karantina perikanan [ASUMSI] |
| `KR_BIRDNEST` | 54 | Sarang walet: dokumen ekspor + sertifikat kesehatan; pos dilarang |
| `KR_HOMEMADE_FOOD` | 429 | Korea Post: makanan rumahan perlu laporan produksi pangan |
| `KR_JAMU` | 291 | MFDS: jamu/herbal tidak masuk list clearance, diperiksa |
| `KR_BANNED_INGREDIENT` | 97 | MFDS: bahan berbahaya (BKO, sibutramin, merkuri, dll.) |
| `KR_SUPPL_QTY` | 85 | KCS: suplemen kesehatan maks 6 botol |
| `KR_MED_QTY` | 643 | KCS: obat tidak masuk list clearance; maks 6 botol / 3 bulan; resep asing tidak diterima |
| `KR_TOBACCO` | 208 | KCS: tembakau kena pajak konsumsi, tidak masuk list clearance |
| `KR_RADIO` | 17 | KR: perangkat radio wajib KC |
| `KR_VALUE_2000` | 70 | KCS: >USD 2.000 deklarasi impor umum |
| `ID_COSMETIC_QTY` | 1,206 | BPOM 27/2022: kosmetik maks 20 pcs per penerima |
| `ID_BANNED_INGREDIENT` | 39 | BPOM: kosmetik/suplemen bahan dilarang (merkuri, hidrokuinon, sibutramin) |
| `ID_FOOD_KG` | 312 | BPOM 28/2023: pangan olahan pribadi maks 5 kg |
| `ID_MEAT_PRODUCT` | 35 | Produk daging (dendeng/sosis): ditolak forwarder, sertifikat karantina tidak realistis untuk jastip |
| `ID_MEAT_EXTRACT` | 172 | Pangan berbumbu/ekstrak daging: karantina (UU 21/2019) + label halal |
| `ID_FRESH_MEAT` | 14 | Karantina: daging segar tanpa sertifikat dimusnahkan |
| `ID_FRESH_KIMCHI` | 154 | Kimchi segar: karantina + BPOM (belum terverifikasi -> konservatif) |
| `ID_FRESH_PRODUCE` | 26 | Karantina: akar ginseng segar perlu sertifikat fitosanitari |
| `ID_SUPPL_QTY` | 226 | BPOM 28/2023: suplemen maks 5 pcs per item |
| `ID_MED_QTY` | 66 | BPOM 28/2023: obat cair maks 3 per item |
| `ID_EXCISE` | 192 | Barang kena cukai (alkohol/tembakau) via barang kiriman |
| `ID_IMEI` | 166 | Permenkominfo 1/2020: wajib registrasi IMEI |
| `ID_RADIO` | 29 | Sertifikasi SDPPI/Komdigi perangkat radio |
| `ID_SHOE_BAG_QTY` | 148 | Permendag 36/2023 jo. 3/2024: sepatu/tas maks 2 (dipakai sbg indikator komersial) |
| `ID_CLOTH_QTY` | 144 | Permendag 3/2024 & 17/2025: >5 tekstil jadi = volume komersial (PI + LS) |
| `ID_VALUE_1500` | 160 | PMK 96/2023 jo. 4/2025: >USD 1.500 keluar rezim barang kiriman (PIB) |
| `COMMERCIAL_QTY` | 2,041 | Indikasi jastip/komersial (kuantitas jauh di atas wajar pribadi) |
