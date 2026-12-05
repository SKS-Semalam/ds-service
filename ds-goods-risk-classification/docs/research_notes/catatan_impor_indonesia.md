# Indonesia import rules for barang kiriman and jastip goods from South Korea (status as of Dec 2026)

Research note scope: consignment / e-commerce / personal parcels (barang kiriman) and personal-shopper (jastip) goods coming into Indonesia, with a focus on items commonly shipped from Korea. Each section ends with labelling guidance for a 3-class model (ALLOWED / RESTRICTED / PROHIBITED). Every rule is tagged with its regulation number and the date of the source, because these rules have changed several times since 2023.

---

## Q1. Customs regime for barang kiriman: PMK 96/2023 and its amendments, de minimis, duty and tax rates

### Takeaway
Barang kiriman falls under PMK 96/2023. It was amended first by PMK 111/2023 and then by PMK 4/2025, which took effect on 5 March 2025. Import duty is exempt up to FOB USD 3. From USD 3 to USD 1,500 a flat 7.5% duty applies, except for a list of "specific" goods that pay fixed higher rates: cosmetics and watches 15%, and bags, textiles/garments, footwear and bicycles 25%. Books pay 0%. VAT is also charged. I could not verify a "PMK 111/2025" amending barang kiriman. The amendment numbered 111 is PMK **111/2023**.

### Cited Findings
- PMK 4/2025 is the **second amendment** to PMK 96/2023 on customs, excise and tax for imported and exported consignments. It took effect **5 March 2025** and simplified duty into four rates: **0%, 7.5%, 15%, 25%**. — [Bisnis, 25 Feb 2025](https://ekonomi.bisnis.com/read/20250225/259/1842547/kemenkeu-sederhanakan-tarif-bea-masuk-barang-kiriman-buku-hingga-komestik)
- Changes under PMK 4/2025 (old rate under PMK 96/2023 → new rate):
  - Books, HS 4901–4904: 0% → **0%**
  - Watches, HS 9101/9102: 10% → **15%**
  - Cosmetics, HS 3303–3307: 10–15% → **15%**
  - Iron/steel articles, Ch. 73: 0–20% → **15%**
  - Textile products, Ch. 61/62/63: 15–25% → **25%**
  - Footwear, Ch. 64: 25–30% → **25%**
  - Bags, HS 4202: 15–20% → **25%**
  - Bicycles and e-bikes, HS 8711.60.92–.95, .99 and 8712: 25–40% → **25%**
  - All other goods follow the normal rate under the 2022 tariff book (BTKI 2022). — [Ortax, 10 Mar 2025](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya)
- The previous footwear rate is reported inconsistently: "25–30%" in the Ortax table but "5–30%" in its body text. This only affects the old rate, not the current 25%. — [Ortax](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya)
- **De minimis:** barang kiriman with customs value **below FOB USD 3 is exempt from import duty**. From FOB USD 3 to USD 1,500 a single **7.5%** duty applies, except for the specific goods listed above. — [Ortax](https://ortax.org/pmk-4-2025-simplifikasi-tarif-bea-masuk-barang-kiriman-tertentu-ini-detailnya)
- Before PMK 4/2025, under PMK 96/2023 as amended by PMK 111/2023, **nine groups** were excluded from the 7.5% flat rate and paid the general tariff instead: cosmetics (33.03–33.07), bags (42.02), books (exempt), textiles (Ch. 61–63), footwear (Ch. 64), iron/steel (Ch. 73), bicycles (87.12), watches (91.01–91.02), and e-bikes/scooters (8711.60.92–.99). For these groups, **PPN 11%** and **PPh 22 import of 10% with NPWP / 20% without NPWP** applied. — [DDTCNews, 30 Apr 2024](https://news.ddtc.co.id/berita/nasional/1802296/catat-9-kelompok-barang-kiriman-ini-kena-bea-masuk-15-30-persen)
- **VAT:** for goods imported since 2025, the nominal rate is **12%** on a tax base of **11/12 × import value**, which works out to an effective 11%. A Sept 2025 worked example for an iPhone 17 parcel applies **7.5% duty** plus PPN. The parcel total includes no PPh and no USD 500 deduction. — [DDTCNews, 22 Sep 2025](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya)
- PMK 96/2023 primary texts: [JDIH Kemenkeu PMK 96/2023](https://jdih.kemenkeu.go.id/dok/pmk-96-tahun-2023/overview); [peraturan.go.id PDF](https://peraturan.go.id/files/permenkeu-no-96-tahun-2023.pdf). PMK 4/2025 text: [JDIH Kemenkeu PDF](https://jdih.kemenkeu.go.id/api/download/10a0db67-f63f-43f3-a3c7-1fd0b91479f3/4%20Tahun%202025.pdf).

### Inferences
- Duty calculation logic for a dataset labeller:
  - Value ≤ USD 3: no duty, but PPN still applies. Lartas, BPOM and quarantine rules still apply regardless of value.
  - USD 3–1,500: 7.5% duty, unless the HS falls in the specific list (15% or 25%).
  - Above USD 1,500: treated as regular import. The full MFN tariff and normal import formalities (PIB) apply. The specific article stating this was not retrieved.
- Tax rates are separate from risk class. A pair of Korean sneakers at 25% duty is still ALLOWED unless quantity suggests commercial use.
- Korea–Indonesia CEPA (IK-CEPA, in force 2023) preferential rates generally require a certificate of origin. They are not normally applied to barang kiriman under the flat 7.5% regime. This is not verified for this note.

### Gaps
- I could not find any "PMK 111/2025" on barang kiriman. The known amendments are PMK 111/2023 and PMK 4/2025. I found no post-March-2025 change to the USD 3 de minimis or the 7.5% band. A 2026 change cannot be ruled out without checking JDIH Kemenkeu directly.
- I did not confirm the current PPh 22 treatment for ordinary (non-specific) barang kiriman under PMK 4/2025. The 10%/20% figure is documented for the specific groups as of 2024. The worked example above suggests no PPh for an ordinary parcel.
- I did not confirm the exact handling above USD 1,500 (PIBK vs. full PIB).

---

## Q2. Trade-ministry import restrictions (Lartas) on barang kiriman: Permendag 36/2023 → 3/2024 → 7/2024 → 8/2024 → 16/2025 and its sector regulations

### Takeaway
The early-2024 regime under Permendag 36/2023 and 3/2024 imposed strict per-person limits on many goods: 2 pairs of shoes, 2 bags, 20 cosmetics, 2 phones, 5 electronics, and so on. That regime was **reversed by Permendag 8/2024** (May 2024). Personal barang kiriman then had **no type or quantity limits** except for prohibited or dangerous goods, BPOM, quarantine and excise controls. Permendag 36/2023 as amended was later **revoked** and replaced (announced 30 June 2025) by nine regulations, Permendag 16–24/2025, effective **30 Aug 2025**. Under that regime, clothing and textiles stay under Lartas for commercial importers. Used goods are banned, and the ban is now codified in **Permendag 47/2025**.

### Cited Findings
- Limits under Permendag 3/2024 (amending 36/2023), effective March 2024, as reported for **passengers**. These are historical but useful as "suspicious quantity" anchors:
  - Rice 5 kg; sugar 5 kg
  - Phones, handheld computers and tablets: **2 units per person per arrival within 1 year**
  - Traditional medicine and supplements: up to **USD 1,500**
  - Cosmetics and household supplies: **20 pcs**
  - Toys: USD 1,500
  - Bags: **2 pcs**
  - Other finished textiles (towels, blankets, diapers, sanitary pads, tote bags, etc.): **5 pcs**
  - Alcohol: **1 L**
  - Footwear: **2 pairs**
  - Electronics: **5 units, max USD 1,500**
  - Bicycles: 2 units
  - Medicines: 30 tablets per type; 3 creams/syrups/aerosols per type; prescription supply up to 90 days
  - Herbal medicine, quasi-drugs and health supplements: **5 pcs**
  - — [Detik Finance](https://finance.detik.com/berita-ekonomi-bisnis/d-7273594/daftar-19-barang-bawaan-dari-luar-negeri-yang-dibatasi-beras-hingga-pembalut); background: [Hukumonline](https://www.hukumonline.com/berita/a/daftar-pembatasan-barang-bawaan-dari-luar-negeri-dalam-permendag-36-2023-lt65f7e6ea12fba)
- Permendag 8/2024 (May 2024): "Barang kiriman pribadi tidak ada pembatasan jenis barang kecuali barang dilarang impor dan barang berbahaya" ("personal shipments have no restriction on type of goods except goods prohibited from import and dangerous goods"), per Kemendag official Arif Sulistiyo. Personal shipments are governed by PMK 96/2023 as amended by PMK 111/2023.
  - Restrictions that remain: rough diamonds, non-pharma precursors, nitrocellulose, explosives, ozone-depleting substances, certain cooling-system goods, hazardous materials (B3), HFCs, **non-new lithium batteries**, and non-B3 waste.
  - **BPOM, quarantine and excise** restrictions remain.
  - **Motor vehicles** cannot be imported as personal shipments.
  - DJBC still supervises goods for safety, security, health and environment (K3L). — [DDTCNews, 26 May 2024](https://news.ddtc.co.id/berita/nasional/1802859/batasan-impor-barang-kiriman-pribadi-dihapus-tapi-djbc-ingatkan-ini)
- Permendag 8/2024 also removed limits on goods sent home by migrant workers (PMI) and on passenger personal goods, retroactive to late 2023. — [Kompas.id, 30 Apr 2024](https://www.kompas.id/baca/english/2024/04/30/en-barang-kiriman-pekerja-migran-dan-bawaan-penumpang-tidak-lagi-dibatasi); [DDTCNews](https://news.ddtc.co.id/berita/nasional/1802331/pembebasan-batasan-impor-kiriman-pmi-berlaku-surut-sejak-akhir-2023)
- Permendag 8/2024 was revoked (announced 30 June 2025) and replaced by nine regulations:
  - 16/2025 General import policy
  - 17/2025 Textiles and textile products
  - 18/2025 Agriculture and livestock
  - 19/2025 Salt and fishery
  - 20/2025 Chemicals, B3 and mining
  - **21/2025 Electronics and telematics**
  - 22/2025 Certain industrial goods
  - **23/2025 Consumer goods**
  - **24/2025 Used goods and non-B3 waste**
  - Textiles, batik and finished clothing need PI (import approval), technical considerations from the Industry Ministry, and LS (surveyor report), with border supervision. — [Bisnis, 30 Jun 2025](https://ekonomi.bisnis.com/read/20250630/12/1888955/permendag-82024-resmi-dicabut-ini-9-aturan-penggantinya)
- Permendag 16/2025 and 22/2025 are effective **30 Aug 2025**. Permendag 22/2025 covers steel, tyres, ceramics, glass, plastics and alcohol-based fragrance materials. — [DFDL](https://www.dfdl.com/?p=64157); text: [BPK Permendag 16/2025](https://peraturan.bpk.go.id/Details/323106/permendag-no-16-tahun-2025)
- DJBC publishes a list of "Barang yang dibatasi untuk diimpor berdasarkan Permendag 16/2025" (goods restricted for import under Permendag 16/2025). — [JDIH Kemenkeu PDF](https://jdih.kemenkeu.go.id/api/download/f5addabb-8ce0-4dfd-95bc-8728af0f281a/BARANG%20YANG%20DIBATASI%20UNTUK%20DIIMPOR%20BERDASARKAN%20PERATURAN%20MENTERI%20PERDAGANGAN%20NOMOR%2016%20TAHUN%202025%20TENTANG%20KEBIJAKAN%20DAN%20PENGATURAN%20IMPOR%20SEBAGAIMANA%20TE.pdf) (not fetched; very large)

### Inferences
- For personal barang kiriman as of late 2026, trade-ministry quantity caps on shoes, bags, cosmetics and electronics **no longer apply as hard rules**. This assumes Permendag 16/2025 carried forward the Permendag 8/2024 exemption for personal shipments, which I did not verify. The binding controls are BPOM, quarantine, excise, telecom/IMEI, and the prohibited-goods list.
- Large quantities still matter. Many identical SKUs, such as 10 pairs of the same shoe or 50 lipsticks, make DJBC treat the parcel as **commercial**. Commercial goods then need an importer licence (NIB/API), PI and LS for textiles and clothing, and BPOM marketing authorisation (izin edar). That makes a jastip/commercial-volume parcel **RESTRICTED** in practice.
- The 2024 Permendag 3/2024 figures are reasonable dataset thresholds for flagging "commercial quantity": 2 pairs of shoes, 2 bags, 20 cosmetics, 5 supplements, 2 phones, 5 electronics, 1 L alcohol, 5 kg food.

### Gaps
- I did not read the text of Permendag 16/2025 or 23/2025 to confirm the exact barang kiriman / personal-use exemption wording or any new quantity caps. The DJBC restricted-goods PDF was not fetched.
- I did not find whether any 2026 amendment (e.g., Permendag 37/2025, which exists on peraturan.go.id) changed personal-shipment treatment.

---

## Q3. Jastip and passenger goods: PMK 34/2025 (replacing PMK 203/2017), USD 500, enforcement

### Takeaway
Passenger goods are governed by PMK 203/2017 as amended by **PMK 34/2025** (effective 6 June 2025). Personal goods are duty-free up to **FOB USD 500 per passenger**. Above that, a flat **10% duty** plus PPN applies, with no PPh on personal goods. **Non-personal goods**, which is how jastip is treated, pay 10% duty + PPN + 5% PPh with no USD 500 deduction. Customs and BPOM treat jastip quantities as **commercial**, and food above the personal-use limits is seized and destroyed.

### Cited Findings
- PMK 34/2025 was promulgated **28 May 2025**, effective **6 June 2025**, and revises PMK 203/2017.
  - **Non-personal goods:** 10% duty + PPN/PPnBM + **5% PPh**.
  - **Personal goods above the exemption:** 10% duty + PPN/PPnBM, **no PPh**.
  - Regular hajj pilgrims are fully exempt; special hajj pilgrims are exempt up to USD 2,500. — [Kontan](https://nasional.kontan.co.id/news/jangan-salah-lagi-simak-aturan-terbaru-bea-cukai-soal-barang-bawaan-penumpang); [Bisnis on flat 10%](https://ekonomi.bisnis.com/read/20250604/9/1882406/tarif-bea-masuk-barang-bawaan-penumpang-ditetapkan-rata-10-ini-alasannya)
- The duty-free allowance stays at **USD 500**. — [GNFI](https://www.goodnewsfromindonesia.id/short/aturan-barang-bawaan-luar-negeri-terbaru-batas-bebas-pajak-tetap-us500); [Bisnis, 2 Jan 2026 (headline: goods above USD 500 pay import duty)](https://ekonomi.bisnis.com/read/20260102/259/1941051/catat-bawa-barang-bawaan-di-atas-us500-kena-pungutan-bea-masuk)
- Passenger phone example (Sept 2025): **max 2 phones**; USD 500 deducted from the phone's price; 10% duty; PPh 10% with NPWP or 20% without, as computed in that article. — [DDTCNews](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya)
- Excise allowance for passengers aged 21+ (April 2026):
  - **1 L alcohol (MMEA)**
  - **200 cigarettes**, or **25 cigars**, or **100 g tobacco** (proportional if mixed)
  - Crew: 40 cigarettes or 10 cigars
  - Any **excess is destroyed immediately**; paying duty on it is not an option. — [DDTCNews, 6 Apr 2026](https://news.ddtc.co.id/berita/nasional/1818507/djbc-penumpang-hanya-boleh-bawa-minol-1-liter-dari-luar-negeri)
- Jastip enforcement, milk bun case:
  - Soekarno-Hatta seized **2,564 pcs (~1 ton, ~Rp400 million)** of Thai milk buns from 33 passengers in Feb 2024. They were destroyed on 8 Mar 2024.
  - Kualanamu destroyed 694 pcs from 11 passengers who exceeded **5 kg**.
  - Officials said the quantities were suspected commercial or jastip, and that jastip food needs BPOM izin edar. — [BPOM](https://www.pom.go.id/berita/jangan-asal-jastip-makanan-viral-1-ton-milk-bun-asal-thailand-dimusnahkan)
- Other relevant cases: narcotics smuggled inside **skincare bottles**. — [Detik (headline)](https://news.detik.com/berita/d-7948576/terbongkar-ada-modus-narkoba-diselundupkan-dalam-botol-skincare). Soetta also foiled smuggling of iPhone 16s and liquor. — [Detik Finance (headline)](https://finance.detik.com/berita-ekonomi-bisnis/d-7662485/bea-cukai-gagalkan-penyelundupan-iphone-16-miras-nilainya-miliaran-rupiah)

### Inferences
- Jastip goods are **non-personal/commercial** by nature. In a dataset, a jastip parcel or suitcase is at least RESTRICTED: no USD 500 relief, 5% PPh, BPOM izin edar needed for food, cosmetics and supplements, and IMEI rules for phones. Food, cosmetics or alcohol beyond personal limits are seizure-prone.
- Splitting one jastip order across many parcels or passengers to stay under limits is a known enforcement trigger. The milk-bun case shows multi-passenger aggregation.

### Gaps
- I did not retrieve DJBC's formal wording defining "barang pribadi" vs. "non-pribadi" in PMK 34/2025, or an explicit DJBC jastip statement from 2025–2026.
- No aggregate jastip seizure statistics were found.

---

## Q4. BPOM: cosmetics, food, supplements and traditional medicine for personal use

### Takeaway
BPOM Regulation 27/2022, as amended by 28/2023, sets personal-use limits for passengers and barang kiriman. Personal use needs no SKI (import certificate); anything for sale needs BPOM registration and an SKI. Limits:

| Product | Personal-use limit |
|---|---|
| Cosmetics | **20 pcs per recipient** |
| Supplements / herbal medicine | **5 pcs** (or 5 small boxes) |
| Tablets | 30 |
| Liquids | 3 |
| Processed food | **5 kg** |

### Cited Findings
- **Cosmetics via barang kiriman:** max **20 pcs per recipient** for personal use, under Peraturan BPOM 27/2022. Personal-use cosmetics go through a non-SKI mechanism; **cosmetics for sale require an SKI**. BPOM flagged that the 20-pc allowance is abused for resale, which brings in unregistered (TIE) or hazardous cosmetics. — [BPOM, 6 Jul 2023](https://www.pom.go.id/berita/LANGKAH-KOLABORASI-BADAN-POM-DALAM-RANGKA-OPTIMALISASI-PENGAWASAN-PEMASUKAN-KOSMETIK-MELALUI-BARANG-KIRIMAN)
- Passenger limits under Peraturan BPOM 28/2023:
  - Tablets/capsules: **30 pcs per item**
  - Liquids/aerosols: **3 pcs per item**
  - Prescription medicines: up to **90 days**
  - Psychotropics: foreigners only, with prescription
  - **Narcotics not allowed**
  - Herbal medicine and health supplements: **5 pcs per item** (or 5 small boxes)
  - Cosmetics: **20 pcs**
  - Processed food: **5 kg** excluding alcohol; medical food needs a prescription
  - — [DDTCNews, Oct 2024](https://news.ddtc.co.id/berita/nasional/1806003/penumpang-bawa-obat-dan-makanan-dari-luar-negeri-begini-ketentuannya); text: [Peraturan BPOM 28/2023](https://peraturan.go.id/files/peraturan-bpom-no-28-tahun-2023.pdf)
- Food sold in Indonesia must have **BPOM izin edar**. Excess above 5 kg without a permit is seized. — [BPOM](https://www.pom.go.id/berita/jangan-asal-jastip-makanan-viral-1-ton-milk-bun-asal-thailand-dimusnahkan)
- BPOM and Barantin signed an agreement to strengthen border supervision of pharmaceuticals and food. — [BPOM](https://www.pom.go.id/berita/bpom-dan-barantin-sepakat-perkuat-pengawasan-sediaan-farmasi-dan-makanan-di-perbatasan)

### Inferences
Korea-specific labelling under BPOM rules (personal limits applied per recipient or shipment):

| Item | ALLOWED | RESTRICTED | PROHIBITED |
|---|---|---|---|
| K-beauty skincare / makeup | ≤20 pcs | >20 pcs, or clearly for resale (needs BPOM notification + SKI) | Cosmetics with banned ingredients (mercury, hydroquinone, high-dose retinoic acid in "whitening" products) |
| Ramyeon, gochujang, snacks, seaweed, kimchi (non-meat) | ≤5 kg | >5 kg, or jastip volume | — |
| Red ginseng extract / capsules, supplements (e.g., Korea Eundan vitamin C, collagen) | ≤5 pcs per item | >5 pcs | Any containing BPOM-banned substances (e.g., sibutramine slimming pills) |
| Medicines | Within the tablet/liquid limits | Psychotropics, or beyond limits | Narcotics |

- Meat-based food (pork or beef in soups, ramyeon with meat flakes, jerky, sausage) carries quarantine risk as well as BPOM rules. See Q5.

### Gaps
- I did not confirm from the BPOM 28/2023 text that the 30/3/5/5 kg limits apply identically to barang kiriman as to passengers. Only the 20-pc cosmetics limit is confirmed for barang kiriman, under BPOM 27/2022.
- No 2025–2026 BPOM statistics on rejected barang kiriman cosmetics were found.

---

## Q5. Prohibited goods: narcotics, weapons, pornography, used clothing, plants/animals (quarantine), meat, counterfeits, e-cigarettes, alcohol

### Takeaway
PROHIBITED categories relevant to Korea parcels:

- **Used clothing and used goods.** The ban is reaffirmed under Permendag 47/2025 (prohibited import goods) and Permendag 24/2025 (used goods). Enforcement is very active, and Korea is named as a suspected source.
- **Narcotics and psychotropics.** Concealment in skincare has been detected.
- Weapons, knives, explosives, pornography, counterfeit goods, live animals and insects, hazardous materials, and non-new lithium batteries.
- Alcohol and tobacco above the allowances: the excess is destroyed.
- Quarantine-carrier media (plants, seeds, fresh produce, fresh or processed meat) without quarantine certificates are refused or destroyed.

### Cited Findings
- Used clothing:
  - Kemendag reiterated (Mar 2025) that imported used clothes are **illegal**. — [Bisnis, 26 Mar 2025](https://ekonomi.bisnis.com/read/20250326/12/1864936/kemendag-tegaskan-baju-impor-bekas-adalah-ilegal)
  - Kemendag said illegal used clothing is suspected to come from **Korea, Japan, and China**. — [Bisnis, 2 Nov 2025](https://ekonomi.bisnis.com/read/20251102/12/1925330/kemendag-impor-pakaian-bekas-ilegal-diduga-berasal-dari-korea-jepang-china/1)
  - Post-border supervision was tightened. — [Bisnis, 7 Nov 2025](https://ekonomi.bisnis.com/read/20251107/12/1927051/kemendag-tangkal-pakaian-bekas-impor-lewat-pengawasan-post-border)
  - Permendag 24/2025 on used goods: [BPK](https://peraturan.bpk.go.id/Details/330412/permendag-no-24-tahun-2025)
- Used-clothing seizure statistics, citing **Permendag 47/2025 on goods prohibited for import**:
  - Cumulative seizures of ~**Rp248.11 billion**. The itemised values sum to ~Rp238 billion, an internal discrepancy in the article.
  - Examples: Cikarang, Mar 2023, ~7,000 bales, Rp80 billion; Patimban, 30 Jan 2026, 1,200 cartons, Rp8.3 billion; Surabaya, 13 Jan 2026, 463 cartons; West Java, 19,391 bales, Rp112.35 billion (also reported as "Rp112 billion burned").
  - Sanctions are closure of premises and destruction. — [CNBC Indonesia, 4 Feb 2026](https://www.cnbcindonesia.com/news/20260204143133-4-708153/ri-banjir-thrifting-ilegal-negara-sita-baju-bekas-impor-rp248-miliar/amp); [Metro TV](https://www.metrotvnews.com/read/bw6Cgr13-thrifting-dilarang-rp112-miliar-pakaian-bekas-dibakar); Permendag 47/2025 text: [peraturan.go.id](https://www.peraturan.go.id/filespengundangan/permendag-no-47-tahun-2025.pdf)
- Courier (DHL Indonesia) prohibited list:
  - Gold bars and currency
  - Animals, including hatching eggs and insects
  - Human remains
  - **Counterfeit or pirated goods**
  - **Narcotics**
  - Hazardous or flammable materials
  - **Knives**
  - **Pornography**
  - Bearer negotiable instruments
  - Refined sucrose
  - Certain air conditioners
- DHL also lists as restricted: **used goods**, iron/steel, medicines, textiles, paper/wood, **toys**, **electronics**, **telecom products**. — [DHL Indonesia](https://www.dhl.com/discover/id-id/e-commerce-advice/e-commerce-best-practice/customs-clearance-guide-indonesia-prohibited-restricted-items)
- Under Permendag 8/2024, items excluded from personal barang kiriman: explosives, precursors, ozone-depleting substances, B3 (hazardous materials), **non-new lithium batteries**, non-B3 waste, motor vehicles. — [DDTCNews](https://news.ddtc.co.id/berita/nasional/1802859/batasan-impor-barang-kiriman-pribadi-dihapus-tapi-djbc-ingatkan-ini)
- Alcohol and tobacco above the allowances are destroyed on the spot. — [DDTCNews, Apr 2026](https://news.ddtc.co.id/berita/nasional/1818507/djbc-penumpang-hanya-boleh-bawa-minol-1-liter-dari-luar-negeri)
- Quarantine enforcement:
  - Barantin applies "zero tolerance" to problematic imported commodities. — [VOI](https://voi.id/en/amp/586731)
  - Barantin destroyed 312 t of feed containing **pig DNA**. — [VOI](https://voi.id/en/amp/586730)
  - Kepri quarantine rejected **8.8 t of salted vegetables from China**. — [Metro TV](https://www.metrotvnews.com/read/NLMCJ57Y-karantina-kepri-tolak-impor-88-ton-sayuran-asin-asal-tiongkok)

### Inferences
Korea-specific PROHIBITED examples for the dataset:

- Second-hand clothes, shoes or bags ("preloved" or thrift bales)
- Counterfeit K-pop merchandise or fake designer bags
- Narcotics, including CBD/hemp products
- Fireworks, aerosol spray cans in bulk, knives
- Adult/pornographic material
- Used or refurbished lithium batteries and power banks shipped alone
- Live animals or insects
- Alcohol (soju, makgeolli) in barang kiriman: high risk. In passenger baggage, more than 1 L is destroyed.

Likely RESTRICTED (quarantine certificate needed) and treated as prohibited in practice if undeclared:

- Fresh kimchi or other fresh vegetables, fresh or raw ginseng roots, seeds, plants, fruit
- Meat products: pork or beef jerky, sausage, bone broth, ramyeon whose sachets contain meat (lower risk if commercially processed)

### Gaps
- I did not retrieve the text of UU 21/2019 or the Barantin list of carrier media requiring certificates for small personal parcels. There is no source here on whether commercially packaged ramyeon or kimchi needs a quarantine certificate.
- **E-cigarettes / HPTL** (vape liquid, pods) in barang kiriman: no source retrieved. These are excise goods (BKC) and need excise stamps (pita cukai), so treat them as RESTRICTED to PROHIBITED in parcels. This is unverified.
- Whether barang kiriman can lawfully contain alcohol or tobacco at all (vs. the passenger allowance only) was not confirmed.
- I did not read the full Permendag 47/2025 list.

---

## Q6. Electronics: IMEI registration and SDPPI (postel) certification

### Takeaway
Phones, tablets and handheld computers (HKT) must have their **IMEI registered** under Permenkominfo 1/2020. Passengers register through DJBC (ecd.beacukai.go.id), with a maximum of 2 units. Unregistered devices are blocked from Indonesian networks. Parcel-imported phones pay 7.5% duty plus PPN. Radio and telecom devices are listed as restricted (telecom products).

### Cited Findings
- **Permenkominfo 1/2020** requires IMEI registration for phones, computers and tablets. Passengers register through DJBC online at **ecd.beacukai.go.id**, with a **max of 2 phones** for passengers. For a parcel phone, the iPhone 17 example applied 7.5% duty plus PPN with no USD 500 deduction. — [DDTCNews, 22 Sep 2025](https://news.ddtc.co.id/berita/nasional/1813872/beli-iphone-17-dari-luar-negeri-berapa-bea-masuk-dan-pajaknya)
- IMEI registration via DJBC is still exempt from duty up to USD 500 when certain conditions are met. — [DDTCNews (headline)](https://news.ddtc.co.id/berita/nasional/1803893/daftar-imei-di-djbc-terdekat-masih-dibebaskan-bea-masuk-us500-asal)
- There are three registration routes: DJBC, mobile operator (for foreign tourists), and Kemenperin (for importers and manufacturers). — [Bisnis, 2022](https://ekonomi.bisnis.com/read/20221124/259/1601718/perbedaan-daftar-imei-via-bea-cukai-kemenperin-dan-operator-seluler)
- Phones bought domestically cannot use the DJBC IMEI registration route; DJBC warns about registration scams. — [DDTCNews](https://news.ddtc.co.id/berita/nasional/1803630/waspada-penipuan-daftar-imei-tak-bisa-untuk-ponsel-pembelian-domestik)
- Telecom products are listed as restricted items for courier import. — [DHL Indonesia](https://www.dhl.com/discover/id-id/e-commerce-advice/e-commerce-best-practice/customs-clearance-guide-indonesia-prohibited-restricted-items)

### Inferences

| Item | ALLOWED | RESTRICTED |
|---|---|---|
| Phones / tablets (Galaxy, iPhone) | — | Always at least RESTRICTED: IMEI registration and taxes; ≥3 units or jastip volume needs importer registration via Kemenperin |
| Non-radio electronics (hair dryers, rice cookers, chargers) | Small personal quantities | — |
| Radio / Bluetooth / Wi-Fi devices (earbuds, smartwatches, routers, drones) | Single personal units of mainstream brands (low risk in practice) | Bulk, or uncertified devices (need SDPPI/Komdigi postel certification) |

### Gaps
- I did not retrieve a primary source on SDPPI (now Komdigi) postel certification for personal parcel imports.
- I did not confirm the exact process and unit limit for registering an IMEI on a phone arriving by barang kiriman (vs. passenger).
- Telematics Lartas under Permendag 21/2025 was not read.

---

## Consolidated dataset labelling catalogue (Korea → Indonesia, late 2026)

This catalogue synthesises the cited findings above. Where a rule is unverified, the relevant section's Gaps list says so.

| Item | ALLOWED | RESTRICTED | PROHIBITED |
|---|---|---|---|
| K-beauty (skincare, makeup, sunscreen, sheet masks) | ≤20 pcs, personal (15% duty) | >20 pcs, resale or jastip (BPOM notification + SKI); unregistered whitening products | Products with mercury, hydroquinone or banned ingredients; counterfeit brands |
| Perfume | Personal | Bulk (alcohol-based fragrance materials fall under Permendag 22/2025) | — |
| K-pop albums, photocards, lightsticks, posters, books | Personal (books 0%; lightsticks are batteried electronics) | Large jastip lots | Counterfeit or pirated merch; pornographic content |
| Clothing / textiles (new) | Personal (25% duty) | Commercial volumes (PI + LS + Kemenperin technical considerations, Permendag 17/2025) | **Used clothing** |
| Shoes | Personal (25%) | Many pairs or same SKU (commercial) | Used shoes; counterfeit |
| Bags | Personal (25%) | Commercial volume | Used bags in bulk; counterfeit luxury |
| Watches | Personal (15%) | Commercial volume | Counterfeit |
| Ramyeon, snacks, gochujang, doenjang, seaweed | ≤5 kg personal | >5 kg or jastip (BPOM izin edar) | — |
| Kimchi (fresh, fermented) | Small packaged personal quantity (low certainty) | Quarantine and BPOM; >5 kg | — |
| Meat products (jerky, sausage, bone broth, pork items) | — | Quarantine certificate + halal labelling for sale | Undeclared or uncertified fresh meat (often destroyed) |
| Red ginseng extract / capsules / tea | ≤5 pcs | >5 pcs or jastip | Fresh roots without phytosanitary certificate (de facto) |
| Health supplements (vitamins, collagen) | ≤5 pcs per item | >5 pcs or resale | With banned or medicinal substances |
| Medicines | Within 30 tablets / 3 liquids / 90-day prescription | Psychotropics (with prescription) | Narcotics |
| Soju, makgeolli, beer | Passenger ≤1 L | Parcels (excise rules) | Passenger excess (destroyed) |
| Cigarettes / tobacco | Passenger ≤200 sticks | Parcels (excise rules) | Passenger excess (destroyed) |
| E-cigarettes / vape liquid | — | Excise stamps needed (unverified) | — |
| Phones / tablets | — | Always (IMEI registration; 2-unit passenger limit) | — |
| Laptops and other electronics | Personal units | Radio-device certification; bulk | Used or non-new lithium batteries shipped alone |
| Knives, weapons, explosives, fireworks, airsoft | — | — | All |
| Live animals, insects, seeds, plants | — | Quarantine permit | Undeclared, or without permit |
| Gold bars, cash, negotiable instruments | — | — | All (courier rules) |

Duty and tax quick reference for barang kiriman (PMK 96/2023 as amended by PMK 4/2025, effective 5 Mar 2025):

- **Value ≤ FOB USD 3:** 0% duty.
- **FOB USD 3–1,500:** 7.5% duty, except:
  - Cosmetics: 15%
  - Watches: 15%
  - Iron/steel: 15%
  - Bags: 25%
  - Textiles/garments: 25%
  - Footwear: 25%
  - Bicycles and e-bikes: 25%
  - Books: 0%
- **VAT:** 12% × 11/12 of import value (effective 11%).
- **PPh 22:** 10% with NPWP / 20% without, documented for the specific goods groups (2024). Not confirmed for ordinary goods.

Passenger quick reference (PMK 34/2025, effective 6 Jun 2025):

- USD 500 duty-free for personal goods.
- Above that, flat 10% duty + PPN, no PPh.
- Non-personal / jastip goods: 10% duty + PPN + 5% PPh, with no USD 500 deduction.
