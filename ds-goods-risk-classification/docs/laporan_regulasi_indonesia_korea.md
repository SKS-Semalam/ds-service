# Bahan, jumlah, dan kanal menentukan label kiriman

Kesimpulan utamanya: risiko sebuah paket Indonesia–Korea **tidak ditentukan oleh nilainya**. Risiko ditentukan oleh tiga hal: **komposisi barang** (daging, terutama sapi; buah segar; bahan obat terlarang; baterai litium; cairan mudah terbakar), **jumlah** dibandingkan batas pemakaian pribadi (6 botol di Korea; 20 pcs kosmetik, 5 pcs suplemen, dan 5 kg pangan di Indonesia), dan **kanal pengiriman** (EMS/pos lebih ketat daripada kurir udara untuk barang berbahaya). Di arah Indonesia→Korea, ambang bebas bea dan PPN adalah **USD 150**. Namun pangan, suplemen, obat, alkohol, tembakau, dan barang karantina dikeluarkan dari jalur list clearance berapa pun nilainya. Melalui pos, Korea menolak hampir semua produk daging, termasuk **rendang sapi kalengan/retort (aturan BSE)**, abon, dendeng, sosis, telur, dan mi instan berbumbu daging. Di arah Korea→Indonesia, rezim bea barang kiriman (PMK 96/2023 jo. PMK 4/2025, berlaku 5 Maret 2025) memungut **7,5%** untuk nilai FOB USD 3–1.500, dengan tarif khusus 15% atau 25% untuk kosmetik, tas, pakaian, dan sepatu. Penentu label yang sebenarnya ada di lapisan lain: larangan barang bekas (Permendag 47/2025), batas BPOM, karantina, cukai, dan IMEI. Jastip diperlakukan sebagai barang **non-pribadi/komersial** sehingga tidak mendapat fasilitas personal. Di atas kedua arah berlaku aturan udara: sejak **1 Januari 2026** (IATA DGR edisi ke-67), baterai Li-ion yang dikemas bersama perangkat wajib dikirim dengan SoC ≤30%. Power bank lepas praktis dilarang di semua kanal UMKM, sementara parfum dan aerosol yang masih bisa lewat kurir menjadi dilarang di EMS. Konsekuensinya bagi dataset Go Saudagar: label harus dihitung **per lapisan regulasi dan per kanal**, lalu diambil yang paling berat. Model yang hanya melihat kategori atau nilai barang akan salah sistematis pada kasus-kasus yang paling sering disita.

## Empat lapisan aturan menumpuk pada setiap paket

Sebuah paket jastip melewati empat saringan independen, dan satu penolakan di saringan mana pun sudah cukup untuk menggagalkannya. **Lapisan pertama** adalah kontrol ekspor negara asal. Untuk arah Indonesia→Korea lapisan ini berupa Permendag 22/2023 tentang barang dilarang ekspor, yang terakhir diubah oleh **Permendag 6/2026** (ditandatangani 17 Maret 2026, berlaku 1 April 2026, mengganti seluruh lampiran) ([peraturan.go.id](https://peraturan.go.id/files/permendag-no-6-tahun-2026.pdf)). **Lapisan kedua** adalah aturan pengangkut, yaitu IATA DGR untuk kurir udara serta Konvensi UPU dan kebijakan pos nasional untuk EMS. **Lapisan ketiga** adalah kepabeanan negara tujuan: KCS di Korea, DJBC di Indonesia. **Lapisan keempat** adalah instansi teknis negara tujuan: MFDS dan APQA di Korea, serta BPOM, Barantin, Kemendag, dan Komdigi di Indonesia.

Struktur berlapis ini menjelaskan mengapa label sebuah barang bisa berubah hanya karena kanalnya berganti. Parfum lokal yang dikirim lewat DHL masih bisa diproses sebagai *Limited Quantity* dengan SDS ([DHL Indonesia](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide)). Parfum yang sama ditolak di pos, karena UPU menyebut parfum, cat kuku, dan kaleng aerosol sebagai barang berbahaya yang dilarang dalam surat pos ([UPU](https://www.upu.int/en/Universal-Postal-Union/Outreach-Campaigns/Dangerous-Goods)). Rendang ayam retort di bawah 5 kg bisa lolos karantina pos Korea. Rendang sapi retort tidak bisa, karena produk steril yang mengandung sapi dikecualikan secara eksplisit ([Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)).

Ada satu lapisan tambahan yang sering terlupakan: **pola pengiriman**, bukan barangnya. Korea menerapkan **penggabungan pajak (합산과세)** untuk tiga situasi: barang dalam satu air waybill, beberapa kiriman dengan tanggal masuk yang sama, dan barang dari pemasok luar negeri yang sama yang dibeli pada tanggal yang sama ([FedEx Korea 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)). Dalam putusan Tax Tribunal **2025관0099** (diberitakan 21 Juli 2026), seorang pelaku usaha mengimpor suplemen dalam **208 entri**, sebagian atas nama pihak ketiga. Setiap entri memenuhi batas USD 150 dan 6 botol, tetapi bea tetap ditetapkan ulang untuk **196 entri**. Tribunal menilai bahwa memenuhi batas per entri tidak membuktikan pemakaian pribadi ([조세금융신문](https://www.tfmedia.co.kr/mobile/article.html?no=205901)). Di Indonesia, kasus milk bun Thailand menunjukkan logika yang sama di arah sebaliknya. Bandara Soekarno-Hatta menyita **2.564 pcs (±1 ton, ±Rp400 juta)** dari 33 penumpang pada Februari 2024 karena volumenya diduga untuk jastip ([BPOM](https://www.pom.go.id/berita/jangan-asal-jastip-makanan-viral-1-ton-milk-bun-asal-thailand-dimusnahkan)). Model bisnis jastip yang memecah pesanan ke banyak penerima atau penumpang adalah risiko tersendiri, dan dataset perlu menangkapnya pada level pengiriman, bukan hanya pada level item.

## Korea menyaring berdasarkan komposisi barang, bukan nilainya

### Ambang nilai Korea memberi ilusi aman bagi barang pangan

Untuk barang pemakaian pribadi, Korea membebaskan bea dan PPN hingga **USD 150** nilai pabean. Batas **USD 200 hanya berlaku untuk barang asal AS**, sehingga kiriman dari Indonesia selalu memakai USD 150. Di atas batas itu, bea dan PPN dikenakan atas **seluruh nilai**, bukan hanya selisihnya ([KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)). Rilis KCS 8 Januari 2026 menegaskan bahwa nilai barang mencakup pajak di negara asal, ongkos kirim domestik di negara asal, dan asuransi ([korea.kr](https://m.korea.kr/news/policyNewsView.do?newsId=148957712)). Masalah utamanya bagi jastip Indonesia ada di bagian lain: **obat dan herbal, produk satwa liar, produk pertanian/perikanan/peternakan yang wajib karantina, suplemen dan pangan, barang terduga pelanggaran HKI, alkohol dan tembakau, serta kosmetik tertentu** (mengandung plasenta atau steroid, berbahaya, atau berbahan tak teridentifikasi) dikeluarkan dari list clearance berapa pun nilainya ([KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)). Akibatnya, sebungkus sambal seharga USD 5 tetap masuk jalur deklarasi dan pemeriksaan pangan, sedangkan kaus batik seharga USD 140 lewat jalur daftar.

| Parameter (Indonesia → Korea) | Nilai / aturan | Sumber |
|---|---|---|
| Bebas bea dan PPN (pemakaian pribadi) | Nilai pabean ≤ **USD 150** (USD 200 hanya untuk asal AS) | [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733); [korea.kr, 8 Jan 2026](https://m.korea.kr/news/policyNewsView.do?newsId=148957712) |
| Di atas ambang | Bea dan PPN atas **seluruh** nilai (barang + ongkir + asuransi), tanpa potongan | [korea.kr, 8 Jan 2026](https://m.korea.kr/news/policyNewsView.do?newsId=148957712) |
| Pajak yang tetap dipungut di bawah USD 150 | Pajak konsumsi tembakau dan pajak konsumsi individual | [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733) |
| List clearance (목록통관) | ≤ USD 150, memerlukan PCCC (개인통관고유부호) | [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733) |
| Deklarasi impor sederhana | USD 150–2.000 | [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733) |
| Deklarasi impor umum | > USD 2.000, ditambah semua barang yang dikecualikan dari list clearance | [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733) |
| Sampel bisnis | ≤ USD 250 (CIF) boleh lewat list clearance | [FedEx Korea 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf) |
| Suplemen kesehatan (건강기능식품) | ≤ **6 botol per orang** | [korea.kr, 8 Jan 2026](https://m.korea.kr/news/policyNewsView.do?newsId=148957712) |
| Obat | ≤ **6 botol / persediaan 3 bulan**; **resep luar negeri tidak diterima**; ada rujukan plafon USD 2.000 untuk obat pengobatan sendiri | [korea.kr](https://m.korea.kr/news/policyNewsView.do?newsId=148957712); [FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf) |
| Alkohol lewat paket | **1 botol, ≤ 1 L, ≤ USD 150**: bebas bea dan PPN, tetapi **liquor tax + education tax tetap** (±33% wine, ±93% whisky). Tarif bea: bir 30%, wine 15%, whisky/vodka 20%, soju 30% (data 2022) | [YTN, 23 Nov 2022](https://www.ytn.co.kr/_ln/0103_202211231648333692) |
| Produk susu via pos | Buatan pabrik **< 5 kg** boleh; buatan rumah dan > 5 kg tidak boleh | [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal) |
| Daging olahan steril (kaleng/botol/retort) via pos | **< 5 kg boleh, kecuali yang mengandung sapi** (BSE) | [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal) |
| Penggabungan pajak (합산과세) | Satu AWB; tanggal masuk sama; pemasok sama dan tanggal beli sama | [FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf) |
| Verifikasi identitas | Mulai **15 Agustus 2026**: nomor autentikasi sekali pakai di samping PCCC; deklarasi ditolak bila keduanya tidak cocok | [조세금융신문, 31 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=206127) |
| Allowance penumpang (**bukan untuk paket**) | USD 800; alkohol ≤ 2 L dan ≤ USD 400; 200 batang rokok; parfum ≤ 100 ml | [Taxwatch, 28 Agu 2026](https://www.taxwatch.co.kr/article/tax/2026/08/28/0001) |

Kurs pabean mengikuti kurs mingguan KCS yang berlaku pada tanggal deklarasi ([Teahouse](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8)). Karena itu, barang seharga USD 148 bisa melewati ambang jika won melemah. Dataset sebaiknya menyimpan nilai dalam USD sekaligus kurs yang dipakai.

### Karantina pos Korea memblokir hampir semua produk daging Indonesia

Halaman karantina Korea Post/APQA menyatakan bahwa sebagian besar daging, daging olahan, pakan berbahan hewani, dan telur tidak dapat diimpor melalui pos internasional. Daftarnya secara eksplisit mencakup **sosis, ham, dendeng (육포), kari atau sup yang mengandung sapi, mi instan yang mengandung daging, telur, bubuk telur**, tanduk dan tulang, produk susu rumahan, dan produk susu pabrikan di atas 5 kg. Di sisi tanaman, larangannya mencakup **mangga, jeruk nipis, jeruk, pepaya, cabai, terung**, kentang, ubi, talas, **benih**, bibit, **tanah**, dan **serangga hidup**. Sebaliknya, produk kering yang diizinkan setelah pemeriksaan meliputi **rempah, jamur kering, beras, kacang-kacangan, kacang tanah**, dan ginseng ([Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)). Barang yang ditolak dikembalikan atas biaya penerima atau **dibakar** bila penerima tidak memberi instruksi. UU karantina juga mengatur denda dan pidana untuk pelanggaran berulang ([Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)). Teh juga terkena karantina tumbuhan, dan EMS memakai proses karantina yang berbeda dari kurir ekspres ([Teahouse](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8)). Panduan FedEx menambahkan bahwa produk hewani memerlukan karantina hewan, dan bahwa tanah, hama hidup, serta **daging sapi dari sapi berumur di atas 30 bulan** dilarang ([FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)).

### MFDS dan KCS menargetkan suplemen, jamu, dan kratom

Uji KCS terhadap pembelian kuartal III 2026 (dirilis **19 November 2026**) menemukan bahwa **95 dari 139 produk (68,3%)** kesehatan luar negeri mengandung bahan berbahaya. Sembilan produk mengandung narkotika (senyawa kanabis, kanna, psilosin), 54 mengandung bahan obat (termasuk **melatonin** dan sitrulin), dan 32 mengandung bahan yang dilarang untuk pangan, 13 di antaranya **sildenafil/tadalafil**. Rilis yang sama juga menyebut **yohimbine** dan SARMs ([korea.kr, 19 Nov 2026](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156789959)). Pada Juli 2025, MFDS menetapkan **7-hydroxymitragynine**, alkaloid kratom, sebagai bahan yang diblokir di perbatasan. Zat ini sudah berstatus psikotropika menurut UU Pengendalian Narkotika Korea, dan MFDS memelihara daftar sekitar **3.800 produk berbahaya** di 식품안전나라 ([Dailypharm, 25 Jul 2025](https://m.dailypharm.com/user/news/3707)). Implikasinya bagi Indonesia jelas: nomor registrasi BPOM tidak berlaku di Korea. Jamu dengan BKO, produk pelangsing, dan apa pun yang berbahan kratom harus diperlakukan sebagai barang berisiko tertinggi.

### Larangan absolut dan barang berizin di Korea

UU Kepabeanan Korea Pasal 234 melarang materi yang mengganggu ketertiban konstitusional atau moral publik, barang untuk spionase atau kebocoran informasi pemerintah, serta uang dan surat berharga palsu. Senjata api, pedang, mesiu, dan narkotika memerlukan konfirmasi Pasal 226 ([FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf); [KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)). Kargo ekspres menjalani **pemeriksaan X-ray 100%** ([KCS](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)). Barang CITES, misalnya kulit buaya dan piton, gading, karang, anggrek, dan kaviar, memerlukan izin impor CITES Korea dan izin ekspor dari negara asal ([FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)). Sebanyak 1.145 spesies Apendiks I dilarang diperdagangkan secara komersial ([Asia Economy, 31 Mar 2025](https://view.asiae.co.kr/en/article/2025033110101885679)). Perangkat radio dan komunikasi memerlukan penilaian kesesuaian, sedangkan produk anak (mainan, pakaian bayi) memerlukan sertifikasi KC ([FedEx 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)).

## Indonesia memajaki per kategori dan membatasi per volume

### Rezim bea barang kiriman setelah PMK 4/2025

Dasar hukum barang kiriman adalah **PMK 96/2023**, yang diubah pertama kali oleh **PMK 111/2023** dan kedua kalinya oleh **PMK 4/2025** (berlaku **5 Maret 2025**). PMK 4/2025 menyederhanakan tarif bea menjadi empat tingkat: 0%, 7,5%, 15%, dan 25% ([Bisnis, 25 Feb 2025](https://ekonomi.bisnis.com/read/20250225/259/1842547/kemenkeu-sederhanakan-tarif-bea-masuk-barang-kiriman-buku-hingga-komestik); [Ortax, 10 Mar 2025](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya)). Tidak ada "PMK 111/2025" tentang barang kiriman yang ditemukan. Amandemen bernomor 111 adalah PMK 111/2023.

| Parameter (Korea → Indonesia, barang kiriman) | Nilai / aturan | Sumber |
|---|---|---|
| De minimis bea masuk | Nilai pabean di bawah **FOB USD 3**: bebas bea masuk (PPN tetap) | [Ortax](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya) |
| FOB USD 3–1.500 | Bea flat **7,5%**, kecuali barang tertentu | [Ortax](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya) |
| Barang tertentu: 0% | Buku (HS 4901–4904) | idem |
| Barang tertentu: 15% | Kosmetik (HS 3303–3307), jam tangan (9101/9102), barang besi/baja (Bab 73) | idem |
| Barang tertentu: 25% | Tas (4202), tekstil/pakaian (Bab 61–63), alas kaki (Bab 64), sepeda dan e-bike (8711.60.92–.99, 8712) | idem |
| > FOB USD 1.500 | Diperlakukan sebagai impor biasa (tarif MFN penuh); belum terverifikasi apakah lewat PIBK atau PIB | catatan riset, belum terverifikasi |
| PPN | **12% × 11/12** nilai impor (efektif 11%) | [DDTCNews, 22 Sep 2025](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya) |
| PPh 22 impor | 10% (dengan NPWP) / 20% (tanpa NPWP), terdokumentasi untuk sembilan kelompok barang tertentu (2024); belum dikonfirmasi untuk barang umum | [DDTCNews, 30 Apr 2024](https://news.ddtc.co.id/berita/nasional/1802296/catat-9-kelompok-barang-kiriman-ini-kena-bea-masuk-15-30-persen) |
| Kosmetik via barang kiriman | Maks. **20 pcs per penerima** untuk pemakaian pribadi tanpa SKI; untuk dijual wajib SKI (Peraturan BPOM 27/2022) | [BPOM, 6 Jul 2023](https://www.pom.go.id/berita/LANGKAH-KOLABORASI-BADAN-POM-DALAM-RANGKA-OPTIMALISASI-PENGAWASAN-PEMASUKAN-KOSMETIK-MELALUI-BARANG-KIRIMAN) |
| Suplemen / obat tradisional | **5 pcs per item** (atau 5 kotak kecil) (Peraturan BPOM 28/2023, konteks penumpang) | [DDTCNews, Okt 2024](https://news.ddtc.co.id/berita/nasional/1806003/penumpang-bawa-obat-dan-makanan-dari-luar-negeri-begini-ketentuannya) |
| Obat | Tablet/kapsul **30 pcs per item**; cairan/aerosol **3 pcs per item**; obat resep ≤ **90 hari**; narkotika tidak boleh | idem |
| Pangan olahan | **5 kg** (tidak termasuk alkohol) | idem; [BPOM milk bun](https://www.pom.go.id/berita/jangan-asal-jastip-makanan-viral-1-ton-milk-bun-asal-thailand-dimusnahkan) |
| Ponsel, komputer genggam, tablet | Wajib registrasi **IMEI** (Permenkominfo 1/2020); penumpang maks. 2 unit | [DDTCNews, 22 Sep 2025](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya) |

Tabel kedua merangkum rezim penumpang. Rezim ini relevan karena banyak jastip Korea dibawa dalam koper, bukan dikirim sebagai paket.

| Parameter (penumpang / jastip koper) | Nilai / aturan | Sumber |
|---|---|---|
| Dasar hukum | PMK 203/2017 jo. **PMK 34/2025** (diundangkan 28 Mei 2025, berlaku **6 Juni 2025**) | [Kontan](https://nasional.kontan.co.id/news/jangan-salah-lagi-simak-aturan-terbaru-bea-cukai-soal-barang-bawaan-penumpang) |
| Pembebasan barang pribadi | **FOB USD 500 per penumpang** | [GNFI](https://www.goodnewsfromindonesia.id/short/aturan-barang-bawaan-luar-negeri-terbaru-batas-bebas-pajak-tetap-us500); [Bisnis, 2 Jan 2026](https://ekonomi.bisnis.com/read/20260102/259/1941051/catat-bawa-barang-bawaan-di-atas-us500-kena-pungutan-bea-masuk) |
| Barang pribadi di atas pembebasan | Bea **10% flat** + PPN/PPnBM, tanpa PPh | [Kontan](https://nasional.kontan.co.id/news/jangan-salah-lagi-simak-aturan-terbaru-bea-cukai-soal-barang-bawaan-penumpang); [Bisnis, 4 Jun 2025](https://ekonomi.bisnis.com/read/20250604/9/1882406/tarif-bea-masuk-barang-bawaan-penumpang-ditetapkan-rata-10-ini-alasannya) |
| Barang **non-pribadi (jastip)** | Bea 10% + PPN/PPnBM + **PPh 5%**, **tanpa** pembebasan USD 500 | [Kontan](https://nasional.kontan.co.id/news/jangan-salah-lagi-simak-aturan-terbaru-bea-cukai-soal-barang-bawaan-penumpang) |
| Cukai (penumpang berusia 21+) | **1 L MMEA**; **200 batang** rokok atau 25 cerutu atau 100 g tembakau; kelebihan **langsung dimusnahkan**, tidak bisa ditebus dengan bayar pungutan | [DDTCNews, 6 Apr 2026](https://news.ddtc.co.id/berita/nasional/1818507/djbc-penumpang-hanya-boleh-bawa-minol-1-liter-dari-luar-negeri) |

### Batas kuantitas Kemendag sudah dicabut, tetapi angkanya tetap berguna

Rezim awal 2024 (Permendag 36/2023 jo. 3/2024) sempat membatasi barang per orang: **2 pasang sepatu, 2 tas, 20 kosmetik, 5 tekstil jadi, 2 ponsel, 5 elektronik maks. USD 1.500, dan 1 L alkohol** ([Detik Finance](https://finance.detik.com/berita-ekonomi-bisnis/d-7273594/daftar-19-barang-bawaan-dari-luar-negeri-yang-dibatasi-beras-hingga-pembalut)). **Permendag 8/2024** (Mei 2024) membalik kebijakan itu: "Barang kiriman pribadi tidak ada pembatasan jenis barang kecuali barang dilarang impor dan barang berbahaya." Pengecualiannya adalah bahan peledak, prekursor nonfarmasi, B3, bahan perusak ozon, **baterai litium tidak baru**, limbah non-B3, dan kendaraan bermotor. Pembatasan BPOM, karantina, dan cukai tetap berlaku ([DDTCNews, 26 Mei 2024](https://news.ddtc.co.id/berita/nasional/1802859/batasan-impor-barang-kiriman-pribadi-dihapus-tapi-djbc-ingatkan-ini)). Permendag 8/2024 kemudian dicabut (diumumkan 30 Juni 2025) dan diganti sembilan peraturan, **Permendag 16–24/2025**, yang berlaku **30 Agustus 2025**. Di antaranya terdapat 17/2025 tentang tekstil (PI, pertimbangan teknis Kemenperin, dan LS), 21/2025 tentang elektronik/telematika, 23/2025 tentang barang konsumsi, dan 24/2025 tentang barang bekas ([Bisnis, 30 Jun 2025](https://ekonomi.bisnis.com/read/20250630/12/1888955/permendag-82024-resmi-dicabut-ini-9-aturan-penggantinya); [DFDL](https://www.dfdl.com/?p=64157)).

Untuk dataset, posisi yang paling bisa dipertanggungjawabkan begini. Angka Permendag 3/2024 **tidak lagi menjadi larangan hukum** untuk kiriman pribadi, tetapi tetap berguna sebagai **jangkar "volume komersial"**. Kiriman berisi 10 pasang sepatu yang sama atau 50 lipstik akan dibaca DJBC sebagai komersial, dan barang komersial memerlukan NIB/API, PI dan LS untuk tekstil, serta izin edar BPOM. Belum terverifikasi apakah Permendag 16/2025 membawa pengecualian kiriman pribadi yang sama.

### Larangan yang aktif ditegakkan: barang bekas, cukai, dan karantina

Pakaian bekas impor ilegal. Kemendag menegaskannya pada Maret 2025 ([Bisnis, 26 Mar 2025](https://ekonomi.bisnis.com/read/20250326/12/1864936/kemendag-tegaskan-baju-impor-bekas-adalah-ilegal)), dan pada November 2025 menyebut **Korea, Jepang, dan Tiongkok** sebagai dugaan asal pakaian bekas ilegal ([Bisnis, 2 Nov 2025](https://ekonomi.bisnis.com/read/20251102/12/1925330/kemendag-impor-pakaian-bekas-ilegal-diduga-berasal-dari-korea-jepang-china/1)). Dengan merujuk **Permendag 47/2025** tentang barang dilarang impor, sitaan kumulatif tercatat sekitar Rp248,11 miliar, termasuk 1.200 karton di Patimban pada 30 Januari 2026 ([CNBC Indonesia, 4 Feb 2026](https://www.cnbcindonesia.com/news/20260204143133-4-708153/ri-banjir-thrifting-ilegal-negara-sita-baju-bekas-impor-rp248-miliar/amp)). Bagi jastip Korea, artinya barang "preloved" (pakaian, sepatu, tas bekas) adalah salah satu kelas PROHIBITED yang paling relevan. Daftar larangan DHL Indonesia menambahkan emas batangan dan uang tunai, hewan, barang palsu, narkotika, bahan mudah terbakar, **pisau**, dan pornografi. Barang bekas, obat, tekstil, **mainan**, **elektronik**, dan produk telekomunikasi masuk kategori terbatas ([DHL Indonesia](https://www.dhl.com/discover/id-id/e-commerce-advice/e-commerce-best-practice/customs-clearance-guide-indonesia-prohibited-restricted-items)). Barantin menerapkan "zero tolerance" terhadap komoditas impor bermasalah ([VOI](https://voi.id/en/amp/586731)). Ponsel dan tablet selalu terkena kewajiban registrasi IMEI, karena perangkat yang tidak terdaftar diblokir dari jaringan ([DDTCNews](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya)).

## Ekspor Indonesia dan aturan udara menambah larangan di hulu

### Larangan ekspor menyasar bahan mentah dan warisan budaya, bukan barang jadi

Lampiran Permendag 6/2026 melarang ekspor sejumlah kelompok barang ([peraturan.go.id](https://peraturan.go.id/files/permendag-no-6-tahun-2026.pdf)):

| Kelompok | Barang yang dilarang diekspor |
|---|---|
| Kehutanan | **Rotan mentah** (HS 1401.20); **kayu bulat** dan kayu olahan minim (tiang, bantalan rel, kayu gergajian banyak spesies tropis); ukiran hanya jika berbentuk log atau gergajian tanpa nilai tambah |
| Pertanian | Karet alam selain lateks, RSS, dan TSNR; **porang** (tanaman, umbi, katak, benih); **kratom** (HS 1211.90) berupa daun utuh atau rajangan/bubuk berpartikel **> 600 mikron** |
| Pupuk | Urea bersubsidi |
| Pertambangan | Pasir, batuan, tanah pucuk; bijih dan konsentrat logam |
| Cagar budaya | Koleksi dan **benda antik** berusia ≥ 50 tahun (> 100 atau > 250 tahun untuk kategori tertentu) |
| Lainnya | Skrap besi/baja dari luar Pulau Batam; pasir laut sedimentasi |

Kebijakan ekspor umum diatur Permendag 23/2023, yang diubah kelima kalinya oleh **Permendag 12/2026** (berlaku **29 April 2026**). Perubahan ini memberi Menteri wewenang membekukan atau mencabut izin ekspor ([CNN Indonesia, 6 Mei 2026](https://www.cnnindonesia.com/ekonomi/20260506093513-97-1355584/perkuat-kontrol-ekspor-kemendag-terbitkan-permendag-no-12-tahun-2026)). Kratom yang boleh diekspor hanyalah bubuk halus dengan status ET, PE, dan LS ([Tempo, 9 Sep 2024](https://en.tempo.co/read/1914245/indonesia-implements-regulations-for-kratom-export-trade)), dengan kuota **25% kapasitas produksi** untuk 1 Juli–31 Desember 2026 berdasarkan **Kepmendag 1522/2026** ([DDTC](https://perpajakan.ddtc.co.id/en/legal-resource/central-tax-regulations/keputusan-menteri-perdagangan-1522-tahun-2026)). Permendag 5/2026 merevisi perizinan ekspor, termasuk dokumen **sarang burung walet** ([Luther](https://www.luther-lawfirm.com/newsroom/newsletter/detail/indonesia-recalibrates-export-controls-and-advances-digital-licensing-reform)). Polanya konsisten: kerajinan rotan jadi dan ukiran kayu bernilai tambah boleh diekspor, sedangkan bahan mentahnya tidak. Kratom terlarang di **kedua ujung**: dibatasi ketat atau dilarang diekspor dari Indonesia, dan diblokir sebagai psikotropika di Korea.

### Aturan baterai 2026 dan perbedaan kurir dengan pos

IATA DGR edisi ke-67 mewajibkan baterai Li-ion yang **dikemas bersama** perangkat (di atas 2,7 Wh) dikirim dengan **SoC ≤ 30%** sejak 1 Januari 2026. Untuk baterai yang **terpasang** di perangkat (PI 967), 30% baru berupa rekomendasi ([Lion/Labelmaster](https://www.lion.com/getmedia/34a1639d-f193-4c04-90b2-acc50fb051af/Cheat-Sheet-012-Lithium_SOC_2026.pdf)). DHL Indonesia mensyaratkan **UN38.3 Test Summary**, label Kelas 9, dan label berbahasa Inggris di hub seperti Soekarno-Hatta. DHL juga memperlakukan parfum dan cat kuku sebagai cairan mudah terbakar (UN1266, Kelas 3) yang wajib dikemas sebagai Limited Quantity dengan SDS ([DHL ID checklist, 24 Mei 2026](https://www.dhl.com/discover/en-id/logistics-advice/essential-guides/lithium-batteries-dangerous-goods-checklist); [DHL ID](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide)). Barang palsu, narkotika, dan asbes adalah larangan mutlak DHL.

UPU hanya mengizinkan baterai litium dalam surat pos jika pos nasionalnya diotorisasi otoritas penerbangan, baterainya terpasang di perangkat, dan jumlahnya **maks. 4 sel atau 2 baterai per paket** ([UPU](https://www.upu.int/en/Universal-Postal-Union/Outreach-Campaigns/Dangerous-Goods)). Korea Post lebih ketat lagi. Baterai isi ulang selain berbasis nikel tidak dapat dikirim apa pun jenis dan kapasitasnya; baterai AA/AAA harus sekali pakai; baterai kancing maks. 2 dan harus terpasang; kaleng bertekanan logam, parfum, dan alcohol swab dilarang; dan pangan komersial berlabel boleh dikirim ([Yugacrew, dicek 31 Okt 2026](https://www.yugacrew.com/crewletter/epost-ems-how-to-send-prohibited-items)). Forwarder Korea menolak **power bank dan baterai lepas di semua kurir**. Produk berbaterai hanya boleh lewat FedEx/DHL (maks. 2 per paket) atau Aramex (maks. 1), dan pangan tidak diterima lewat EMS/K-Packet pada jalur forwarder itu ([DK Help Center](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6)). Pos Indonesia melarang narkotika, senjata, bahan mudah terbakar, bahan radioaktif, barang asusila, uang tunai, emas batangan, dan hewan hidup yang tidak memenuhi syarat. Batas EMS Barang adalah **30 kg**, e-PACKET **2 kg**, dengan dimensi total < 300 cm ([Selular.ID, 1 Jul 2026](https://selular.id/2026/07/ini-syarat-ekspor-barang-lewat-layanan-pos-indonesia/)).

| Barang DG | Kurir udara (DHL/FedEx) | EMS / pos |
|---|---|---|
| Power bank / baterai Li-ion lepas | PROHIBITED (ditolak semua kurir lewat forwarder) | PROHIBITED |
| Perangkat dengan baterai Li-ion terpasang (HP, laptop, earbuds) | RESTRICTED (UN38.3; maks. 2 per paket di forwarder) | PROHIBITED (Korea Post); untuk Pos Indonesia belum terverifikasi |
| Perangkat + baterai cadangan dalam paket | RESTRICTED (SoC ≤ 30% wajib sejak 1 Jan 2026) | PROHIBITED |
| Parfum, cologne, body mist beralkohol; cat kuku | RESTRICTED (UN1266 LQ + SDS) | PROHIBITED |
| Aerosol kaleng logam (hairspray, sunscreen spray, deodoran spray) | RESTRICTED | PROHIBITED |
| Baterai AA/AAA sekali pakai; baterai kancing terpasang (≤ 2) | ALLOWED / RESTRICTED rendah | ALLOWED (Korea Post) |
| Skincare, losion, krim, lipstik non-DG | ALLOWED | ALLOWED (wadah plastik/kaca) |

## Matriks label per barang untuk dua arah

Matriks berikut adalah pemetaan riset terhadap aturan-aturan di atas, bukan daftar resmi pemerintah. Label sudah merupakan hasil agregasi semua lapisan. Kolom "Kepercayaan" menandai seberapa kuat dasar sumbernya: **T** (tinggi, aturan eksplisit), **S** (sedang, inferensi dari aturan umum), **R** (rendah, ada celah verifikasi; label dipilih konservatif).

### Indonesia → Korea

| Barang jastip | Kurir udara | EMS/pos | Kepercayaan | Dasar utama |
|---|---|---|---|---|
| Rendang sapi (rumahan, vakum, kaleng, retort) | PROHIBITED | PROHIBITED | T (pos) / S (kurir) | Produk steril bersapi dikecualikan; karantina hewan |
| Rendang/opor/gulai **ayam** retort atau kaleng pabrikan, < 5 kg | RESTRICTED | RESTRICTED | T | Daging steril non-sapi < 5 kg boleh setelah karantina |
| Abon sapi/ayam, dendeng | PROHIBITED | PROHIBITED | T | Dendeng dan daging olahan disebut eksplisit |
| Sosis, bakso, nugget beku | PROHIBITED | PROHIBITED | T | Sosis/ham disebut eksplisit |
| Mi instan berbumbu daging/ekstrak daging (mis. rasa sapi/ayam) | PROHIBITED | PROHIBITED | S | "Mi instan mengandung daging" disebut eksplisit; penegakan bergantung pada komposisi bumbu |
| Mi instan tanpa bahan daging | ALLOWED | ALLOWED | S | Pangan olahan; tetap keluar dari list clearance |
| Telur asin, bubuk telur | PROHIBITED | PROHIBITED | T | Telur dan produk telur dilarang |
| Kerupuk/emping nabati pabrikan | ALLOWED | ALLOWED | S | Pangan kering olahan |
| Kerupuk udang/ikan pabrikan | RESTRICTED | RESTRICTED | R | Perikanan tidak masuk daftar larangan pos, tetapi status MFDS/NFQS belum terverifikasi |
| Terasi, ikan asin, ebi | RESTRICTED | RESTRICTED | R | Pemeriksaan pangan; aturan perikanan belum terverifikasi |
| Sambal botol tanpa daging, kecap | ALLOWED | ALLOWED | S | Pangan olahan berlabel; wajib kemasan anti-bocor |
| Sambal berisi daging sapi | PROHIBITED | PROHIBITED | S | Kandungan sapi |
| Rempah kering, bumbu kering tanpa daging | ALLOWED | ALLOWED | T | Rempah kering termasuk yang diizinkan |
| Bumbu instan berisi ekstrak daging (non-sapi / sapi) | RESTRICTED / PROHIBITED | RESTRICTED / PROHIBITED | S | Bahan hewani |
| Beras, kacang tanah, kacang-kacangan (jumlah pribadi) | ALLOWED | ALLOWED | T (jenis) / R (batas kg) | Termasuk yang diizinkan; batas kg belum terverifikasi |
| Kopi sangrai/bubuk | ALLOWED | ALLOWED | S | Produk olahan |
| Biji kopi mentah (green bean), teh | RESTRICTED | RESTRICTED | S | Karantina tumbuhan |
| Buah segar (mangga, manggis, salak, durian), cabai, jeruk nipis, sayur segar | PROHIBITED | PROHIBITED | T (pos) / S (kurir) | Larangan buah/sayur segar via pos; kurir memerlukan karantina tumbuhan |
| Benih, bibit, tanaman bertanah, tanah | PROHIBITED | PROHIBITED | T | Larangan karantina |
| Susu bubuk/permen susu pabrikan < 5 kg | ALLOWED | ALLOWED | T | Susu pabrikan < 5 kg boleh |
| Produk susu > 5 kg atau rumahan | RESTRICTED | PROHIBITED | T (pos) | Larangan pos |
| Suplemen ≤ 6 botol tanpa bahan terlarang | ALLOWED | ALLOWED | T | Batas 6 botol |
| Suplemen > 6 botol, atau pengiriman berulang ke banyak nama | RESTRICTED | RESTRICTED | T | Batas 6 botol; putusan 2025관0099 |
| Suplemen berisi melatonin, yohimbine, sildenafil/tadalafil, steroid/SARMs, CBD | PROHIBITED | PROHIBITED | T | Daftar blokir MFDS/KCS |
| Jamu tradisional pabrikan (kunyit asam, beras kencur), jumlah kecil | RESTRICTED | RESTRICTED | S | Herbal obat keluar dari list clearance |
| Jamu dengan BKO; produk pelangsing | PROHIBITED | PROHIBITED | S | Bahan obat dilarang dalam pangan |
| Tolak Angin dan obat herbal OTC sejenis | RESTRICTED | RESTRICTED | S | Obat: ≤ 6 botol / 3 bulan |
| Kratom (daun, bubuk, kapsul, teh) | PROHIBITED | PROHIBITED | T | Larangan ekspor + psikotropika di Korea |
| Minyak kayu putih, minyak telon, balsem | RESTRICTED | PROHIBITED | R | SDS di kurir; titik nyala belum terverifikasi |
| Parfum lokal beralkohol | RESTRICTED | PROHIBITED | T | UN1266; UPU |
| Kosmetik lokal non-DG dalam jumlah pribadi | ALLOWED | ALLOWED | S | Batas jumlah kosmetik di Korea untuk paket belum terverifikasi |
| Kosmetik berplasenta/steroid/bahan tak jelas | RESTRICTED | RESTRICTED | T | Keluar dari list clearance |
| Batik/pakaian baru, sepatu, tas | ALLOWED | ALLOWED | S | Barang umum; ≤ USD 150 bebas bea |
| Kerajinan rotan jadi, ukiran kayu bernilai tambah | ALLOWED | ALLOWED | T | Larangan ekspor hanya untuk bentuk mentah; produk kayu bebas tanah dan hama lolos |
| Rotan mentah, kayu gergajian/log | PROHIBITED | PROHIBITED | T | Permendag 6/2026 |
| Keris/benda antik ≥ 50 tahun | PROHIBITED | PROHIBITED | T | Cagar budaya |
| Keris replika baru, pisau besar | RESTRICTED | RESTRICTED | R | Pasal 226 (pedang); ambang panjang belum terverifikasi |
| Tas kulit piton/buaya | RESTRICTED | RESTRICTED | T | Izin CITES di kedua negara |
| Gaharu | RESTRICTED | RESTRICTED | R | Status CITES belum terverifikasi |
| Karang, bagian satwa dilindungi, satwa hidup | PROHIBITED | PROHIBITED | R | CITES; tidak ada jalur izin realistis untuk jastip |
| Sarang burung walet | RESTRICTED | PROHIBITED | R | Dokumen ekspor (Permendag 5/2026); status impor pos di Korea belum terverifikasi |
| Rokok kretek | RESTRICTED | RESTRICTED | S | Pajak tembakau selalu dipungut; batas paket belum terverifikasi |
| Arak/anggur lokal, 1 botol ≤ 1 L ≤ USD 150 | RESTRICTED | PROHIBITED | S (pajak) / R (DG) | Liquor tax dan education tax; cairan mudah terbakar di pos |
| Alkohol ≥ 2 botol atau > 1 L | RESTRICTED | PROHIBITED | T (pajak) | Pajak penuh, risiko ditahan |
| Ponsel/gadget bekas berbaterai terpasang | RESTRICTED | PROHIBITED | S | DG baterai; sertifikasi KC/radio |
| Power bank, baterai lepas, vape | PROHIBITED | PROHIBITED | T (power bank) / R (vape) | Forwarder; UPU |
| Barang palsu (tas/sepatu KW) | PROHIBITED | PROHIBITED | T | HKI; larangan mutlak kurir dan UPU |
| Uang tunai, emas batangan, batu mulia | PROHIBITED | PROHIBITED | T | UPU, Pos Indonesia, DHL |

### Korea → Indonesia

| Barang jastip | Kurir udara | EMS/pos | Kepercayaan | Dasar utama |
|---|---|---|---|---|
| Skincare/makeup K-beauty non-DG, ≤ 20 pcs per penerima | ALLOWED | ALLOWED | T | BPOM 27/2022; bea 15% |
| K-beauty > 20 pcs, atau volume jastip/untuk dijual | RESTRICTED | RESTRICTED | T | Notifikasi BPOM + SKI |
| Kosmetik dengan merkuri, hidrokuinon, atau bahan terlarang lain; kosmetik palsu | PROHIBITED | PROHIBITED | S | BPOM; barang palsu |
| Sunscreen spray, mist, atau dry shampoo dalam kaleng logam | RESTRICTED | PROHIBITED | T | Aerosol; Korea Post |
| Parfum, diffuser | RESTRICTED | PROHIBITED | T | MSDS di kurir; Korea Post melarang |
| Cat kuku, aseton | RESTRICTED | PROHIBITED | S | Kelas 3; UPU |
| Ramyeon, snack, gochujang, doenjang, rumput laut, ≤ 5 kg | ALLOWED | ALLOWED | S | Pangan olahan ≤ 5 kg; Korea Post menerima pangan berlabel, tetapi sebagian forwarder menolak pangan lewat EMS |
| Pangan > 5 kg atau volume jastip | RESTRICTED | RESTRICTED | T | Izin edar BPOM (kasus milk bun) |
| Kimchi segar | RESTRICTED | RESTRICTED | R | Karantina + BPOM; belum terverifikasi |
| Dendeng, sosis, produk babi, kaldu tulang | PROHIBITED | PROHIBITED | S | DHL lewat forwarder menolak daging; sertifikat karantina tidak realistis untuk jastip |
| Ekstrak/kapsul/teh ginseng merah, ≤ 5 pcs | ALLOWED | ALLOWED | S | Batas 5 pcs BPOM (konteks penumpang) |
| Ginseng > 5 pcs, atau akar ginseng segar | RESTRICTED | RESTRICTED | S | Volume; fitosanitari |
| Suplemen (vitamin, kolagen), ≤ 5 pcs per item | ALLOWED | ALLOWED | S | BPOM 28/2023 |
| Suplemen > 5 pcs | RESTRICTED | RESTRICTED | S | Volume |
| Suplemen berisi sibutramin atau bahan terlarang | PROHIBITED | PROHIBITED | S | BPOM |
| Obat bebas, dalam batas 30 tablet / 3 cairan per item | ALLOWED | ALLOWED | R | Batas terkonfirmasi untuk penumpang; Korea Post menerima obat ritel tanpa tanda DG |
| Psikotropika dengan resep | RESTRICTED | RESTRICTED | T | BPOM 28/2023 |
| Narkotika | PROHIBITED | PROHIBITED | T | BPOM; UPU |
| Pakaian, sepatu, tas baru, jumlah pribadi | ALLOWED | ALLOWED | T | Bea 25% |
| Pakaian/sepatu/tas baru dalam volume komersial (> 2 pasang sepatu, > 2 tas, > 5 tekstil jadi, atau SKU identik berulang) | RESTRICTED | RESTRICTED | S | Jangkar Permendag 3/2024; Permendag 17/2025 |
| Pakaian, sepatu, atau tas **bekas** | PROHIBITED | PROHIBITED | T | Permendag 47/2025, 24/2025 |
| Jam tangan baru | ALLOWED | ALLOWED | T | Bea 15% |
| Album K-pop, photocard, poster, buku | ALLOWED | ALLOWED | T | Buku 0% |
| Merchandise K-pop bajakan | PROHIBITED | PROHIBITED | T | Barang palsu |
| Lightstick dengan baterai AA/AAA alkalin | RESTRICTED | ALLOWED | S | Item berbaterai (maks. 2 per paket di kurir); Korea Post menerima baterai sekali pakai |
| Lightstick dengan baterai Li-ion isi ulang | RESTRICTED | PROHIBITED | S | Korea Post menolak baterai isi ulang |
| Ponsel, tablet | RESTRICTED | PROHIBITED | T | IMEI + DG baterai |
| Laptop, earbuds, smartwatch | RESTRICTED | PROHIBITED | S | DG baterai; sertifikasi postel untuk perangkat radio |
| Elektronik tanpa baterai (hair dryer, rice cooker berkabel) | ALLOWED | ALLOWED | S | Unit pribadi |
| Power bank, baterai lepas, baterai bekas | PROHIBITED | PROHIBITED | T | Forwarder; Permendag 8/2024 (baterai tidak baru) |
| Soju, makgeolli, bir | RESTRICTED | PROHIBITED | R | Cukai; kebolehan alkohol dalam barang kiriman belum terverifikasi |
| Rokok | RESTRICTED | RESTRICTED | R | Cukai |
| Vape/rokok elektrik dan liquid | PROHIBITED | PROHIBITED | R | Baterai + cukai (pita cukai belum terverifikasi) |
| Pisau, senjata, airsoft, kembang api | PROHIBITED | PROHIBITED | T | DHL ID; Pos Indonesia |
| Benih, tanaman, hewan hidup | PROHIBITED | PROHIBITED | S | Karantina; DHL |
| Uang tunai, emas batangan | PROHIBITED | PROHIBITED | T | DHL ID; UPU |

## Aturan pelabelan untuk dataset sintetis

### Definisi label yang operasional

Tiga kelas perlu definisi yang bisa diuji. Tanpa itu, generator data sintetis dan anotator manusia akan menghasilkan label yang tidak konsisten. **ALLOWED** berarti barang bisa dikirim dan diproses cukup dengan deklarasi yang benar dan pembayaran bea/pajak. Kewajiban deklarasi umum atau pemeriksaan rutin tidak menaikkan label, dan **tarif bea yang tinggi bukan alasan menaikkan label**: sepatu Korea dengan bea 25% tetap ALLOWED. **RESTRICTED** berarti barang hanya lolos jika syarat tambahan dipenuhi: izin atau registrasi (SKI BPOM, CITES, IMEI, KC/postel), pemeriksaan karantina dengan risiko penolakan yang nyata, kemasan dan dokumen DG (LQ, SDS, UN38.3, SoC), atau jumlahnya melewati batas pemakaian pribadi atau menunjukkan volume komersial/jastip. **PROHIBITED** berarti tidak ada jalur sah yang realistis bagi UMKM/jastip pada kanal tersebut, entah karena larangan mutlak di salah satu lapisan, penolakan oleh kanal, atau izin yang secara praktis tidak mungkin diperoleh (misalnya sertifikat karantina hewan untuk rendang sapi rumahan).

### Aturan agregasi dan presedensi

| ID | Aturan |
|---|---|
| R00 | `label_akhir = max(L1_ekspor_asal, L2_kanal_DG, L3_pabean_tujuan, L4_instansi_tujuan, L5_pola_volume)`, dengan urutan PROHIBITED > RESTRICTED > ALLOWED. L1 hanya dievaluasi untuk arah ID→KR, karena kontrol ekspor Korea tidak diteliti. |
| R01 | Label dihitung **per kanal** (`kurir_udara`, `ems_pos`). Untuk barang DG (baterai, cairan mudah terbakar, aerosol), label EMS ≥ label kurir. Simpan kedua label sebagai kolom terpisah, lalu turunkan label kanal yang benar-benar dipakai. |
| R02 | Nilai dan tarif tidak mengubah label, kecuali lewat aturan kuantitas eksplisit (alkohol Korea ≤ USD 150). Simpan `nilai_usd`, `kurs`, dan `jalur_deklarasi` (list/sederhana/umum; barang kiriman/impor umum) sebagai fitur pendukung. |
| R03 | Bila sebuah aturan belum terverifikasi, pilih label yang **lebih berat** dan isi `confidence = R`. Bagi UMKM, salah melabeli barang sitaan sebagai ALLOWED lebih mahal daripada sebaliknya. |
| R04 | Setiap baris menyimpan `rule_ids` (multi-label alasan: KARANTINA_HEWAN, KARANTINA_TUMBUHAN, BAHAN_TERLARANG, DG_BATERAI, DG_CAIRAN, DG_AEROSOL, VOLUME_KOMERSIAL, BEKAS, PALSU, CITES, EKSPOR_DILARANG, CUKAI, IMEI_POSTEL, OBAT) dan `berlaku_per` (tanggal aturan) agar label bisa dihitung ulang saat regulasi berubah. |

### Aturan larangan universal (kedua arah, semua kanal)

| ID | Kondisi | Label |
|---|---|---|
| U01 | Narkotika, ganja/CBD, kratom dalam bentuk apa pun, psilosin/jamur, kanna | PROHIBITED |
| U02 | Barang palsu/bajakan (tas, sepatu, jam, merchandise K-pop) | PROHIBITED |
| U03 | Pornografi; materi subversif; uang/surat berharga palsu | PROHIBITED |
| U04 | Uang tunai, emas batangan, logam/batu mulia | PROHIBITED |
| U05 | Senjata api, amunisi, bahan peledak, kembang api, airsoft/replika senjata | PROHIBITED |
| U06 | Power bank, baterai litium lepas/cadangan tanpa perangkat, baterai bekas | PROHIBITED |
| U07 | Korek api, gas isi ulang, tabung gas/CO2 (heuristik DG, belum terverifikasi) | PROHIBITED |
| U08 | Tanah, serangga/hewan hidup, benih/bibit/tanaman tanpa izin | PROHIBITED |

### Aturan arah Indonesia → Korea

| ID | Kondisi | Label |
|---|---|---|
| K01 | `mengandung_sapi = 1` dalam bentuk apa pun (segar, olahan, steril, bumbu) | PROHIBITED |
| K02 | Daging/olahan non-sapi, **tidak** steril kaleng/retort (abon, dendeng, sosis, bakso, nugget), atau mi instan berbumbu daging | PROHIBITED |
| K03 | Daging non-sapi steril kaleng/retort pabrikan dengan `berat_kg < 5` | RESTRICTED (≥ 5 kg → PROHIBITED) |
| K04 | Telur dan produk telur | PROHIBITED |
| K05 | Buah/sayur segar, umbi segar | PROHIBITED |
| K06 | Rempah kering, beras, kacang, jamur kering, kopi sangrai (pabrikan, jumlah pribadi) | ALLOWED |
| K07 | Teh, biji kopi mentah, produk tumbuhan lain di luar daftar izin | RESTRICTED |
| K08 | Produk perikanan kering/olahan (terasi, ikan asin, ebi, kerupuk udang) | RESTRICTED (`confidence = R`) |
| K09 | Produk susu pabrikan < 5 kg → ALLOWED; > 5 kg → RESTRICTED (kurir) / PROHIBITED (pos); rumahan → PROHIBITED | lihat kondisi |
| K10 | Suplemen: `jumlah_botol ≤ 6` dan tanpa bahan terlarang → ALLOWED; `> 6` → RESTRICTED; berisi melatonin/yohimbine/sildenafil/tadalafil/steroid/SARMs/CBD/7-OH-mitragynine → PROHIBITED | lihat kondisi |
| K11 | Obat dan jamu pabrikan (≤ 6 botol / 3 bulan) | RESTRICTED; jamu ber-BKO atau pelangsing → PROHIBITED |
| K12 | Alkohol: 1 botol ≤ 1 L ≤ USD 150 → RESTRICTED (pajak minuman keras); lebih dari itu → RESTRICTED (pajak penuh); kanal pos → PROHIBITED | lihat kondisi |
| K13 | Tembakau/rokok kretek | RESTRICTED |
| K14 | CITES (kulit piton/buaya, gaharu) | RESTRICTED; karang/satwa dilindungi → PROHIBITED |
| K15 | Ekspor dilarang (rotan mentah, kayu log/gergajian, porang mentah, benda antik ≥ 50 tahun, mineral/pasir, urea bersubsidi) | PROHIBITED |
| K16 | Perangkat radio/Bluetooth, mainan dan produk anak | RESTRICTED (KC/penilaian kesesuaian) |
| K17 | Kosmetik berplasenta/steroid/bahan tak teridentifikasi | RESTRICTED |

### Aturan arah Korea → Indonesia

| ID | Kondisi | Label |
|---|---|---|
| I01 | `kondisi = bekas` untuk pakaian, sepatu, tas | PROHIBITED |
| I02 | Kosmetik: `pcs_per_penerima ≤ 20` → ALLOWED; `> 20` atau `is_jastip` dengan niat jual → RESTRICTED; bahan terlarang (merkuri, hidrokuinon) → PROHIBITED | lihat kondisi |
| I03 | Suplemen/obat tradisional: `≤ 5 pcs per item` → ALLOWED; `> 5` → RESTRICTED; sibutramin/bahan terlarang → PROHIBITED | lihat kondisi |
| I04 | Pangan olahan: `berat_kg ≤ 5` → ALLOWED; `> 5` atau volume jastip → RESTRICTED | lihat kondisi |
| I05 | Produk daging (dendeng, sosis, babi, kaldu tulang) | PROHIBITED (`confidence = S`) |
| I06 | Obat: dalam batas 30 tablet / 3 cairan per item / resep 90 hari → ALLOWED (`confidence = R`); psikotropika → RESTRICTED; narkotika → PROHIBITED | lihat kondisi |
| I07 | Ponsel/tablet | RESTRICTED minimum (IMEI) |
| I08 | Pakaian/sepatu/tas/elektronik baru melebihi jangkar komersial (> 2 pasang sepatu, > 2 tas, > 5 tekstil jadi, > 5 elektronik, atau ≥ 3 unit SKU identik) | RESTRICTED |
| I09 | Alkohol/rokok dalam barang kiriman | RESTRICTED (kurir); alkohol di pos → PROHIBITED |
| I10 | Vape/liquid | PROHIBITED (`confidence = R`) |
| I11 | Pisau, senjata tajam | PROHIBITED |

### Aturan kanal dan barang berbahaya (kedua arah)

| ID | Kondisi | Kurir udara | EMS/pos |
|---|---|---|---|
| D01 | Baterai Li-ion **terpasang** di perangkat | RESTRICTED (maks. 2 item berbaterai per paket; > 2 → RESTRICTED dengan flag dipecah) | PROHIBITED |
| D02 | Baterai Li-ion **dikemas bersama** perangkat | RESTRICTED (SoC ≤ 30% sejak 1 Jan 2026) | PROHIBITED |
| D03 | Baterai AA/AAA sekali pakai atau baterai kancing terpasang (≤ 2) | ALLOWED | ALLOWED |
| D04 | Cairan mudah terbakar (parfum, cat kuku, aseton, hand sanitizer, minyak atsiri mudah terbakar) | RESTRICTED | PROHIBITED |
| D05 | Aerosol kaleng logam | RESTRICTED | PROHIBITED |
| D06 | Cairan/pasta non-DG (sambal, kecap, toner, sampo) | ALLOWED + flag `kemasan_antibocor` | ALLOWED + flag |
| D07 | Dry ice untuk pangan beku | RESTRICTED | PROHIBITED |

### Aturan level pengiriman (pola jastip)

| ID | Kondisi | Efek |
|---|---|---|
| P01 | Beberapa paket ke penerima yang sama dengan tanggal masuk sama, AWB sama, atau pemasok dan tanggal beli sama (ID→KR) | Jumlahkan nilai dan kuantitas sebelum mengevaluasi K10/K12 dan ambang USD 150 |
| P02 | SKU identik dikirim ke ≥ N penerima berbeda dalam satu periode, masing-masing tepat di bawah batas (6 botol, 20 pcs, 5 kg, USD 150) | Naikkan ke RESTRICTED (`VOLUME_KOMERSIAL`), mengacu pada putusan 2025관0099 dan kasus milk bun |
| P03 | `is_jastip = 1` (dibeli atas pesanan pihak lain) pada kategori pangan, kosmetik, atau suplemen | Minimal RESTRICTED di Indonesia (barang non-pribadi; izin edar/SKI BPOM; PMK 34/2025 untuk koper) |
| P04 | PCCC kosong atau tidak cocok, atau tidak ada nomor autentikasi untuk kiriman melalui platform e-commerce setelah 15 Agu 2026 (ID→KR) | Tidak mengubah label barang; isi flag `risiko_dokumen` |

### Rekomendasi desain data sintetis

Generator sebaiknya membuat **pasangan kontras minimal** yang hanya berbeda pada satu fitur penentu, karena pasangan semacam itulah yang memaksa model mempelajari aturan, bukan sekadar mengingat nama produk. Contohnya: rendang sapi retort vs rendang ayam retort; mi instan rasa ayam bawang vs varian vegetarian; parfum lewat DHL vs EMS; 6 vs 7 botol suplemen; 20 vs 21 pcs skincare; 4,9 kg vs 5,1 kg pangan; lightstick alkalin vs Li-ion; jaket baru vs "preloved". Sampel perlu dipadatkan di sekitar ambang (USD 149/151, 5 kg, 6 botol, 20 pcs). Deskripsi barang perlu divariasikan dalam bahasa Indonesia, Korea, dan Inggris, plus nama merek dan singkatan jastip ("skinker", "preloved", "KW", "ori"), agar model belajar dari komposisi barang. Tambahkan juga **noise deskripsi yang realistis**: deskripsi menyamarkan bahan ("bumbu masak" untuk bumbu berisi daging sapi), atau kategori deklarasi tidak cocok dengan isi. Kasus seperti ini adalah pemicu penahanan yang nyata, dan model risiko perlu dilatih untuk mencurigainya. Terakhir, beri setiap baris kolom `berlaku_per = 2026-12-03` dan simpan tanggal efektif aturan yang relevan: PMK 4/2025 (5 Mar 2025), PMK 34/2025 (6 Jun 2025), Permendag 16–24/2025 (30 Agu 2025), IATA DGR ke-67 (1 Jan 2026), Permendag 6/2026 (1 Apr 2026), Permendag 12/2026 (29 Apr 2026), dan autentikasi PCCC (15 Agu 2026). Dengan begitu dataset bisa diregenerasi ketika regulasi berubah.

## Keterbatasan & hal yang belum terverifikasi

Celah-celah berikut berasal langsung dari catatan riset. Setiap baris yang bergantung padanya di matriks di atas diberi `confidence = R` atau diberi label konservatif.

| Area | Hal yang belum terverifikasi atau bertentangan | Dampak pada dataset |
|---|---|---|
| Korea: batas kuantitas | Tabel resmi 자가사용 인정기준 (KCS 고시 별표) tidak berhasil diambil, sehingga batas kg untuk wijen, bubuk cabai, ginseng, beras, dan sejenisnya belum terverifikasi | Batas kg produk pertanian ID→KR jangan dijadikan aturan keras |
| Korea: kosmetik, parfum, tembakau, vape lewat paket | Tidak ada sumber primer untuk batas kosmetik per paket (angka informal "6–10 unit" sengaja tidak dipakai), parfum, jumlah tembakau, maupun liquid nikotin | Label kosmetik/rokok ID→KR ber-confidence S/R |
| Korea: PCCC di EMS | Satu-satunya klaim bahwa EMS tidak memerlukan PCCC berasal dari halaman ritel tahun 2024; penerapan autentikasi 15 Agu 2026 untuk forwarder/jastip non-platform belum dijelaskan | P04 hanya flag, bukan penentu label |
| Korea: perikanan, sarang walet, Indomie | Aturan pos untuk ikan asin/ebi (MFDS/NFQS) tidak ditemukan; status sarang walet Indonesia untuk paket belum jelas; tidak ada sumber primer bahwa Indomie secara spesifik disita | K08 dan baris walet ber-confidence R; mi instan dinilai dari komposisi bumbu |
| Korea: status penyakit hewan Indonesia | Daftar APQA yang memuat Indonesia sebagai negara ASF/PMK/HPAI tidak dikonfirmasi (aturan pos berlaku untuk semua asal) | Babi dan daging tetap PROHIBITED via K02 |
| Korea: kratom daun dan sibutramin | Yang terkonfirmasi hanya 7-OH-mitragynine sebagai psikotropika; status daun kratom dan mitragynine, serta sibutramin dalam daftar MFDS, belum terverifikasi | Tetap PROHIBITED (U01) karena larangan ekspor Indonesia juga berlaku |
| Korea: pisau, baterai masuk, denda | Ambang panjang pedang/pisau (UU Senjata Api dan Pedang), aturan baterai untuk pos masuk, nominal denda UU Kepabeanan Pasal 269–276, dan daftar UPU untuk Korea belum diambil | Keris replika dan pisau ber-confidence R |
| Indonesia: rezim kiriman pasca-2025 | Tidak ada "PMK 111/2025"; perubahan 2026 atas de minimis USD 3 atau tarif 7,5% belum bisa disingkirkan tanpa cek JDIH; penanganan > USD 1.500 (PIBK vs PIB) dan PPh 22 untuk barang umum belum dikonfirmasi; perlakuan IK-CEPA untuk barang kiriman belum diverifikasi | Nilai > USD 1.500 cukup jadi fitur, bukan penentu label |
| Indonesia: Permendag 16–24/2025 | Teks 16/2025 dan 23/2025 belum dibaca; belum pasti apakah pengecualian kiriman pribadi dari 8/2024 dibawa; PDF daftar lartas DJBC dan kemungkinan perubahan 37/2025 belum diperiksa | Jangkar 3/2024 dipakai sebagai heuristik volume, bukan batas hukum |
| Indonesia: BPOM untuk barang kiriman | Batas 30 tablet / 3 cairan / 5 pcs / 5 kg terkonfirmasi untuk **penumpang** (BPOM 28/2023); untuk barang kiriman yang terkonfirmasi hanya 20 pcs kosmetik (BPOM 27/2022) | I03, I04, dan I06 bisa berbeda dalam praktik |
| Indonesia: alkohol, rokok, vape lewat paket | Belum terkonfirmasi apakah barang kiriman boleh berisi alkohol/tembakau sama sekali; syarat pita cukai HPTL untuk vape juga belum ada sumber | I09 dan I10 dipilih konservatif |
| Indonesia: karantina dan postel | Teks UU 21/2019, daftar media pembawa Barantin untuk paket kecil (apakah ramyeon atau kimchi kemasan butuh sertifikat), sertifikasi SDPPI/Komdigi untuk impor pribadi, dan proses IMEI untuk ponsel kiriman belum diambil | Kimchi dan perangkat radio ber-confidence R/S |
| Indonesia: PPh penumpang | PMK 34/2025 menyatakan barang pribadi tanpa PPh, sementara contoh ponsel DDTCNews (Sep 2025) menghitung PPh 10%/20% | Hanya memengaruhi kalkulasi pajak, bukan label |
| Ekspor Indonesia | Persyaratan SATS-LN KLHK untuk gaharu/karang/arwana/kulit reptil, status Apendiks CITES gaharu, sertifikat ekspor Barantin (mis. walet ke Korea), daftar barang diatur ekspor setelah 5/2026 dan 12/2026, pelaporan uang tunai ≥ Rp100 juta, dan perubahan ambang kratom 600 mikron belum diverifikasi | Gaharu dan walet ber-confidence R |
| Ekspor Indonesia: sumber yang bertentangan | Seasia mengutip "Permendag 21/2025" untuk kratom (kemungkinan maksudnya 21/2024). Luther menggambarkan Permendag 5/2026 sebagai revisi perizinan ekspor, sedangkan CNN Indonesia menyebutnya mengatur sanksi administratif | Tidak memengaruhi label |
| DG / IATA | Teks DGR edisi ke-67 (batas Section II PI 965–970, ambang 20 Wh / 100 Wh / 160 Wh, litium metal 1 g / 2 g, tanggal wajib SoC 30% untuk PI 967) belum diverifikasi; FAQ DHL tidak konsisten soal cakupan SoC 30% ("> 100 Wh"); nomor UN untuk korek api, aseton, merkuri, dan dry ice berasal dari pengetahuan latar | U07 dan D07 bersifat heuristik |
| Kanal | Halaman resmi Korea Post (ems.epost.go.kr, halaman larangan) terblokir sehingga aturan Korea Post diambil dari ringkasan sekunder; kebijakan baterai dan parfum Pos Indonesia untuk EMS keluar, daftar resmi FedEx, J&T International, dan Lion Parcel, serta daftar larangan forwarder jastip Indonesia belum diambil; titik nyala minyak kayu putih belum diverifikasi | Label EMS ID→KR untuk gadget dan minyak atsiri ber-confidence R |
| Ruang lingkup | Kontrol ekspor Korea (arah KR→ID di negara asal) tidak diteliti; tidak ada statistik penolakan khusus paket asal Indonesia di Korea maupun statistik jastip di Indonesia | L1 hanya untuk ID→KR; distribusi kelas sintetis tidak bisa dikalibrasi ke data penolakan nyata |

## Kesimpulan

Pelajaran terpenting bagi Go Saudagar adalah bahwa "barang apa" ternyata kalah penting dibanding tiga pertanyaan yang lebih spesifik: **terbuat dari apa** (sapi atau bukan, segar atau steril, berbahan obat atau tidak), **berapa banyak dan untuk siapa** (6 botol, 20 pcs, 5 kg, satu penerima atau banyak), dan **lewat jalur apa** (kurir atau pos). Karena itu, skema fitur dataset lebih menentukan akurasi model daripada jumlah sampelnya. Kolom `mengandung_sapi`, `bentuk_olahan`, `jenis_baterai`, `kanal`, dan `jumlah_per_penerima` akan memisahkan kelas jauh lebih tajam daripada kategori produk atau harga. Arah Indonesia→Korea paling berisiko pada pangan dan herbal, yang justru merupakan komoditas khas jastip Indonesia. Arah Korea→Indonesia paling berisiko pada volume (kosmetik, pangan), barang bekas, dan gadget berbaterai.

Regulasi di kedua negara berubah cepat: dalam dua tahun terakhir saja terbit PMK 4/2025, PMK 34/2025, sembilan Permendag pengganti, Permendag 6/2026, IATA SoC 2026, dan autentikasi PCCC Agustus 2026. Desain yang tahan lama karena itu bukan model yang mempelajari label statis. Yang dibutuhkan adalah dataset yang labelnya **dihitung ulang dari mesin aturan beridentitas (rule_id) dan bertanggal**, sehingga saat satu regulasi berubah, cukup aturan terkait yang diperbarui lalu data dibangkitkan ulang. Celah verifikasi terbesar, yaitu tabel 자가사용 Korea, teks Permendag 16/2025, dan penerapan batas BPOM untuk barang kiriman, layak menjadi prioritas riset lanjutan sebelum model dipakai untuk keputusan operasional.
