# Air-transport Dangerous Goods (DG) rules and Indonesian EXPORT restrictions for Indonesia <-> South Korea parcels (courier / postal / air cargo)

Research date: 3 Dec 2026. Tool budget limited (~22 calls). Official Korea Post EMS page (ems.epost.go.kr) blocked fetch (robots); IATA DGR full text is paywalled. Items marked "[background, unverified]" come from general knowledge of IATA DGR / ICAO TI and were NOT confirmed against a source this session. They should be treated as labelling heuristics, not citations.

---

## Q1. IATA DGR classes mapped to everyday consumer goods (lithium batteries, aerosols, perfume, lighters, etc.)

### Takeaway
For SME/jastip parcels, the main DG triggers are lithium batteries (most of all standalone power banks, UN3480), flammable liquids (perfume and nail polish, UN1266 / Class 3) and aerosols (Class 2). From 1 Jan 2026 (IATA DGR 67th ed.), lithium-ion batteries packed with equipment must be shipped at 30% state of charge (SoC) or less. Standalone power banks are effectively PROHIBITED in postal and consumer-courier channels. Perfume and nail polish are RESTRICTED: they need Limited Quantity packing plus an SDS with DHL/FedEx, and they are PROHIBITED in post.

### Cited Findings
- **2026 SoC rule:** From 1 Jan 2026 (IATA DGR 67th Edition), lithium-ion batteries packed with equipment above 2.7 Wh must be offered at no more than 30% SoC. For vehicles with batteries over 100 Wh, an indicated capacity of 25% or less is also acceptable. IATA also *recommends* 30% SoC for UN3481 contained-in-equipment (PI 967) even where it is not mandatory. — [Labelmaster/Lion cheat sheet "Lithium SOC 2026"](https://www.lion.com/getmedia/34a1639d-f193-4c04-90b2-acc50fb051af/Cheat-Sheet-012-Lithium_SOC_2026.pdf); see also [Lion: What's new in the 2026 IATA DGR](https://www.lion.com/lion-news/august-2025/what-s-new-in-the-2026-iata-dgr)
- **DHL 2026 lithium checklist (dated 24 May 2026):**
  - "Batteries packed with equipment now require a verified SoC of less than 30% at handover" (PI 966/PI 969).
  - "You cannot legally ship a lithium battery in 2026 without a valid UN38.3 Test Summary."
  - The Class 9 lithium battery label must be used, the UN number must be at least 12 mm high, and the lithium battery mark needs a 24/7 phone number.
  - New sodium-ion UN numbers: UN3551 (standalone) and UN3552 (packed with equipment), PI 978.
  - Labels must be in English at hubs such as Soekarno-Hatta.
  - Caveat: the page's FAQ says the 30% rule "applies to all lithium-ion and sodium-ion batteries over 100Wh", which is internally inconsistent.
  - [DHL ID lithium batteries DG checklist](https://www.dhl.com/discover/en-id/logistics-advice/essential-guides/lithium-batteries-dangerous-goods-checklist)
- **DHL Indonesia restricted-items guide:**
  - Under 2026 IATA rules, many Li-ion batteries shipped by air must be at 30% SoC or less. Batteries over 100 Wh face stricter protocols, and UN 38.3 documentation is needed.
  - Perfume and nail polish are "flammable liquids (UN 1266, Class 3)" and need Limited Quantity packaging and labelling, plus an SDS that lists the flashpoint.
  - Aerosols are listed as DG.
  - Counterfeit goods, illicit drugs and asbestos are an "absolute ban".
  - [DHL ID restricted items shipping guide](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide)
- **ICAO power bank rule (27 Mar 2026), for passengers and crew:** two power banks per passenger, and no recharging of power banks in flight. The page does not address cargo or mail. — [ICAO news, 28 Mar 2026](https://www.icao.int/news/new-power-bank-restrictions-will-safeguard-international-aviation?pubDate=20260328); also [IATA guidance to operators: power banks](https://www.iata.org/contentassets/90f8038b0eea42069554b2f4530f49ea/guidance-to-operators---power-banks.pdf) (not fetched)
- **Korean forwarder practice (Delivered Korea / DK Help Center):**
  - "Power banks and standalone batteries – Not allowed via any courier."
  - Products containing batteries ship only via FedEx/DHL (max 2 items per package) or Aramex (max 1). They are not accepted via EMS, K-Packet, EMS Premium, UPS or Delivered Standard.
  - Perfume and diffusers are not accepted via EMS/K-Packet/EMS Premium/UPS, but are accepted via FedEx/DHL/Aramex. An MSDS may be required.
  - [DK Help Center prohibited/restricted items](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6)

### Inferences
Suggested item-level labels for the dataset. The UN numbers and limits are [background, unverified] unless they appear in the cited findings above.

| Item | Class / UN | Air courier (DHL/FedEx) | Post (EMS) | Suggested label |
|---|---|---|---|---|
| Standalone power bank / spare Li-ion battery | Cl.9, UN3480 (PI 965) | Most express networks refuse consumer shipments; fully regulated DG on cargo aircraft only (CAO) [background] | Prohibited | PROHIBITED |
| Phone/laptop/earbuds with installed battery | UN3481 (PI 967), ≤100 Wh Section II [background] | Allowed with conditions (≤2 per package at DHL/FedEx via forwarders); SoC ≤30% recommended/required | Korea Post: no rechargeable batteries at all (see Q2); UPU allows some posts up to 4 cells / 2 batteries installed | RESTRICTED |
| Device packed *with* separate battery (e.g. camera + spare pack) | UN3481 (PI 966) | SoC ≤30% mandatory from 2026 | Prohibited | RESTRICTED (courier) / PROHIBITED (post) |
| Battery >100 Wh (up to 160 Wh: Section I/IB) [background] | Cl.9 | Full DG declaration | Prohibited | PROHIBITED for SME |
| E-cigarette / vape (Li battery + nicotine liquid) | UN3481 + Cl.3/6.1 liquid [background] | Many couriers refuse; not confirmed in sources here | Prohibited | PROHIBITED |
| Perfume, EDT, cologne, body mist with alcohol | Cl.3, UN1266 | Limited Quantity packing + SDS | Prohibited (UPU, Korea Post) | RESTRICTED |
| Nail polish, nail polish remover (acetone) | Cl.3, UN1263/UN1090 [background] | LQ + SDS | Prohibited | RESTRICTED |
| Hairspray, deodorant spray, sunscreen spray, dry shampoo | Cl.2.1/2.2, UN1950 aerosols | LQ / DG | Prohibited ("metal pressurized containers") | RESTRICTED |
| Lighters, lighter fluid/gas refill, matches | Cl.2.1/4.1/3 (UN1057, UN1226/1944/1945) [background] | Generally forbidden for consumer shipments | Prohibited | PROHIBITED |
| Strong magnets / magnetised material | Cl.9 UN2807 when the field exceeds the limit [background] | DG only if the field limit is exceeded | Usually accepted if weak | ALLOWED (fridge magnet) / RESTRICTED (large speaker magnets) |
| Dry ice (packing for frozen food) | Cl.9, UN1845 (≤2.5 kg package exception) [background] | DG declaration | Prohibited (UPU names "medicines packed in dry ice") | RESTRICTED |
| Spirits >70% ABV | Forbidden on aircraft [background] | Forbidden | Prohibited | PROHIBITED |
| Alcohol 24–70% ABV (soju, wine, arak) | Cl.3 for >24% [background] | Licensed shippers only; import rules apply | Prohibited | RESTRICTED |
| Hand sanitizer gel, rubbing alcohol, alcohol swabs | Cl.3 | LQ | Korea Post bans alcohol swabs | RESTRICTED |
| Paint (oil/solvent), thinner, glue/adhesive, nail glue | Cl.3 | LQ/DG | Prohibited (UPU: adhesives) | RESTRICTED |
| Bleach, drain cleaner, battery acid, oven cleaner | Cl.8 corrosive | DG | Prohibited | RESTRICTED / PROHIBITED |
| Mercury thermometer / barometer | Cl.8, UN2809/UN3506 [background] | Forbidden for most consumer shipping | Prohibited | PROHIBITED |
| Camping gas canister, CO2 cartridges, fire extinguisher, scuba tank | Cl.2 | DG | Prohibited | PROHIBITED |
| Fireworks, ammunition, flares, party poppers | Cl.1 | Forbidden | Prohibited | PROHIBITED |
| Firelighters, matches, sulphur, charcoal briquettes (self-heating) | Cl.4 | DG | Prohibited | PROHIBITED / RESTRICTED |
| Pesticides, insecticide sprays | Cl.6.1 / Cl.2 | DG | Prohibited | PROHIBITED |
| Minyak kayu putih / balsam / essential oils | Often Cl.3 (flash point dependent; eucalyptus/cajuput oils are combustible) [background] | Often an SDS is requested | Korea Post / EMS: liquid accepted if sealed and non-flammable; flammable not accepted | RESTRICTED |
| Non-DG cosmetics (lotion, cream, shampoo, skincare, lipstick) | Not DG | Allowed | Allowed (some lanes restrict) | ALLOWED |

### Gaps
- Exact current IATA DGR 67th ed. text (PI 965–970 Section II limits, the 20 Wh cell / 100 Wh battery / 160 Wh thresholds, lithium metal 1 g / 2 g, and the date when the 30% SoC rule for UN3481 PI 967 becomes mandatory). This was not verified from an IATA primary source, because the IATA lithium battery guidance PDF was not fetched.
- DHL/FedEx official prohibited lists (e.g., whether DHL Express Indonesia accepts e-cigarettes or alcohol) were not retrieved. DHL's page points to MyGTS.
- J&T International and Lion Parcel international restricted lists: not found or fetched in this session.

---

## Q2. UPU Convention prohibited articles; Pos Indonesia and Korea Post specific bans

### Takeaway
Under UPU rules, dangerous goods are forbidden in international mail except for a few specialised items. The one consumer-relevant exception is lithium batteries installed in equipment (max 4 cells or 2 batteries), and only where the national Post is CAA-authorised. In practice Korea Post is stricter: rechargeable batteries are not accepted at all, and perfume, aerosols (metal pressurized cans) and alcohol swabs are banned. EMS is therefore the most restrictive channel. Perfume, sprays and any battery item should be PROHIBITED when the channel is postal.

### Cited Findings
- **UPU Dangerous Goods campaign:**
  - "Dangerous goods are forbidden in the mail, except for a few specialized items." Named examples: perfume (flammable); nail polish, nail polish remover and manicure goods; aerosol cans; products with flammable liquids, adhesives or corrosives; cleaning fluids; and medicines with alcohol or packed in dry ice.
  - Ordinary medicines (ibuprofen, antacid tablets) are admissible.
  - Other UPU prohibitions: drugs, obscene articles, counterfeit and pirated goods, and valuables (coins, banknotes, gold, silver, precious stones).
  - Lithium batteries are allowed only if the Post is authorised by its CAA, the batteries are installed in the device, there are no more than 4 cells or 2 batteries per package, and the outer packaging is strong.
  - [UPU – Dangerous Goods](https://www.upu.int/en/Universal-Postal-Union/Outreach-Campaigns/Dangerous-Goods)
- **Pos Indonesia international (Selular.ID, 1 Jul 2026):**
  - Prohibited: narcotics and psychotropics; firearms and explosives; flammable materials; radioactive materials; indecent items; cash; gold bars; certain gemstones; live animals not meeting requirements; anything banned by the destination country.
  - Weight limits: EMS Barang and Pos Paket Cepat Internasional 30 kg; EMS Dokumen, Pos Tercatat and e-PACKET 2 kg.
  - Size limits: total dimensions under 300 cm, no side over 150 cm.
  - Required documents: Customs Declaration, invoice, sender ID, English forms, and any export document the product category requires.
  - Liquids need special leak-proof packing.
  - [Selular.ID – Syarat ekspor lewat Pos Indonesia](https://selular.id/2026/07/ini-syarat-ekspor-barang-lewat-layanan-pos-indonesia/)
- **Korea Post EMS (Yugacrew summary of the Korea Post internet post office guidance, checked 31 Oct 2026):**
  - Rechargeable batteries, except nickel-based, "cannot be sent regardless of type or capacity". If the battery is removable, the device may be sent without it.
  - AA/AAA batteries must be disposable. Button cells are allowed, max 2, only when installed in a product.
  - Metal pressurized containers (sprays) are banned; plastic and glass containers are reportedly allowed.
  - Perfume and alcohol swabs are banned.
  - Labelled commercial food can be sent. Homemade food or food in arbitrary containers needs a food manufacturing report.
  - Retail medicines are accepted if they have no DG mark. Prescription medicines need a prescription, and only sealed herbal-shop herbal medicine is accepted.
  - All mail is X-rayed, and prohibited items are returned to the sending post office.
  - [Yugacrew – ePost EMS prohibited items](https://www.yugacrew.com/crewletter/epost-ems-how-to-send-prohibited-items)
- **Korean forwarder:** food is not accepted via EMS/K-Packet/EMS Premium, but is accepted via FedEx/DHL (no meat)/UPS/Aramex. K-Packet is limited to 2 kg. — [DK Help Center](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6)

### Inferences
- For a Korea → Indonesia jastip parcel via EMS, K-beauty items in aerosol cans, perfume, and any gadget with a non-removable Li-ion battery are likely to be returned. Via DHL/FedEx the same items are RESTRICTED (allowed with packing and documentation).
- A dataset could include a "channel" feature, because the same item flips label by channel (post = stricter).
- Cash, gold bars, coins and precious stones are PROHIBITED in post (UPU and Pos Indonesia).

### Gaps
- The official Korea Post EMS restricted page (ems.epost.go.kr) could not be fetched (robots-blocked). Korea Post rules are therefore from a secondary summary.
- No official posindonesia.co.id page on lithium batteries or perfume for international mail was retrieved. Pos Indonesia's battery policy for outbound EMS is unverified.
- UPU Convention article numbers (Art. 19 on prohibitions, in the 2021/2025 Convention) were not verified this session.

---

## Q3. Major courier restrictions (DHL, FedEx, J&T International, Lion Parcel)

### Takeaway
Express couriers (DHL/FedEx) accept more categories than post, but only as DG-compliant shipments (UN38.3, SoC ≤30%, LQ packing, SDS). They absolutely ban counterfeits, illicit drugs and asbestos. On the Korean side, forwarders cap battery-containing items at 2 per package (FedEx/DHL) and ban standalone batteries and power banks outright.

### Cited Findings
- **DHL Indonesia:**
  - Absolute ban: counterfeit goods, illicit drugs, asbestos.
  - Restricted (permits or certificates needed): antiques, seeds, medical devices.
  - Indonesian import side: food and supplements need BPOM registration; electronics and toys need SNI; used electronics and second-hand clothing are heavily restricted.
  - Perfume and nail polish: UN1266 LQ + SDS. Lithium: SoC ≤30% and UN38.3.
  - [DHL ID restricted items guide](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide); [DHL ID customs guide – prohibited/restricted items](https://www.dhl.com/discover/id-id/e-commerce-advice/e-commerce-best-practice/customs-clearance-guide-indonesia-prohibited-restricted-items) (not fetched)
- **Korean forwarder lane rules:** battery items max 2 per package for FedEx/DHL and 1 for Aramex; power banks not allowed via any courier; perfume accepted by FedEx/DHL with an MSDS. — [DK Help Center](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6)

### Inferences
- Standalone power banks are PROHIBITED across all realistic SME channels.

### Gaps
- No primary sources were retrieved for FedEx, J&T International or Lion Parcel international prohibited lists.

---

## Q4. Indonesian EXPORT controls (bans and restrictions)

### Takeaway
Indonesia's export-ban list is Permendag 22/2023 (Barang yang Dilarang untuk Diekspor), last amended by **Permendag 6/2026**, which was signed 17 Mar 2026, took effect 1 Apr 2026 and replaced the whole annex. It bans raw rattan, logs and minimally processed wood, some rubber forms, porang plant material, raw or coarse kratom, subsidised urea, raw minerals/ores, cultural heritage (antiques ≥50 years), iron/steel scrap from outside Batam, and marine sediment sand.

General export policy is Permendag 23/2023 (Kebijakan dan Pengaturan Ekspor), amended for the 5th time by **Permendag 12/2026** (effective 29 Apr 2026). That amendment lets the ministry freeze or revoke export licences.

Kratom is allowed only as fine powder (≤600 microns), with ET/PE/LS licensing and a quota of 25% of production capacity for Jul–Dec 2026 (Kepmendag 1522/2026).

### Cited Findings
- **Permendag 6/2026: what it is.** It is the 4th amendment to Permendag 22/2023 on export-banned goods. Signed 17 Mar 2026 by Minister Budi Santoso, effective 1 Apr 2026, it replaces the Lampiran. The earlier amendments were Permendag 10/2024, 20/2024 and 8/2025. — [Permendag 6/2026 PDF, peraturan.go.id](https://peraturan.go.id/files/permendag-no-6-tahun-2026.pdf)
- **Permendag 6/2026 annex, banned groups (same source):**
  - **I. Kehutanan (forestry):**
    - Rattan (HS 1401.20): whole, split core, bark strips.
    - Logs (HS 4403) and minimally processed wood: poles (4404), railway sleepers (4406), sawn timber (4407, many tropical species, with conditions), flooring strips (4409) and building components (4418).
    - Carvings and wood goods (4420.90, 4421.99, 9702) *only* when they are log or sawn forms with no significant added value.
    - Prefabricated wooden buildings (9406.10.90).
  - **II. Pertanian (agriculture):**
    - Natural rubber (HS 4001.29) other than latex, RSS and TSNR (e.g., cup lump, skim, air-dried sheet).
    - Porang: live plants, tubers, bulbils, seeds, etc.
    - Kratom (HS 1211.90): cut, crushed or powdered with particles >600 microns, and whole leaves, for both pharmaceutical and non-pharmaceutical use (HS 1211.90.17/.18/.19/.98/.99).
  - **III. Subsidised fertilizer:** urea (3102.10.00) and urea in packs of 10 kg or less (3105.10.90).
  - **IV. Mining:**
    - Raw sand, silica/quartz, kaolin, bentonite, marble, granite, basalt, limestone, zeolite, topsoil, etc.
    - Ores and concentrates: iron, nickel, copper, bauxite/aluminium, tin, gold, silver, etc.
    - Grade-threshold chemicals and metals: rare earths, MHP, pig iron, etc.
    - Tin ingots and solder meeting the listed criteria.
  - **V. Cultural heritage:** collections and collectors' items (HS 9705) and antiques (HS 9706), with age criteria of ≥50 years (>100 or >250 years for certain antiques) or cultural significance.
  - **VI. Metal scrap:** iron/steel scrap (HS 7204) when sourced from outside Pulau Batam; tin scrap (8002.00.00).
  - **VII. Marine sedimentation:** sea sand (HS 2505) meeting thresholds, and sedimentation mud (2530.90.90).
  - No arwana/fish entries; the only seeds listed are porang seeds.
- **Permendag 5/2026 and 6/2026 (introduced 17 Mar 2026, effective 1 Apr 2026):**
  - Permendag 5/2026 revises export licensing. Among its changes: simplified tin licensing, revised swiftlet nest (sarang walet) documentation requirements, rice products reclassified as exportable under licensing, and automatic approval for fisheries and rice.
  - Re-exports can be exempt from licensing, and updated validity rules apply to kratom export approvals.
  - [Luther Law Firm – Indonesia recalibrates export controls](https://www.luther-lawfirm.com/newsroom/newsletter/detail/indonesia-recalibrates-export-controls-and-advances-digital-licensing-reform)
  - Conflict: CNN Indonesia describes Permendag 5/2026 as covering *administrative sanctions* for exporters. — [CNN Indonesia](https://www.cnnindonesia.com/ekonomi/20260506093513-97-1355584/perkuat-kontrol-ekspor-kemendag-terbitkan-permendag-no-12-tahun-2026)
- **Permendag 12/2026:**
  - The 5th amendment to Permendag 23/2023 (Kebijakan dan Pengaturan Ekspor), effective 29 Apr 2026.
  - The Minister can suspend, freeze or revoke export business licences, on the Minister's own initiative or at the proposal of another ministry. Decisions go via INATRADE and SINW.
  - Goods that already have a PEB number before a freeze are still processed by Customs.
  - The article names no commodities and reports no change to the ban list.
  - [CNN Indonesia, 6 May 2026](https://www.cnnindonesia.com/ekonomi/20260506093513-97-1355584/perkuat-kontrol-ekspor-kemendag-terbitkan-permendag-no-12-tahun-2026); also [CNBC Indonesia](https://www.cnbcindonesia.com/news/20260504210801-4-732173/muncul-aturan-baru-izin-ekspor-bisa-dicabut-dibekukan-ada-beras-ikan) (not fetched; its headline mentions rice and fish)
- **Kratom:**
  - Permendag 20/2024 sets the kratom types and quantities barred from export; it amends Permendag 22/2023. Permendag 21/2024 sets the types permitted for export.
  - Exporters need Registered Exporter (ET) status, an Export Approval (PE) and a Surveyor Report (LS).
  - Products must be free of microbial contamination, heavy metals and other leaf mixtures.
  - [Tempo, 9 Sep 2024](https://en.tempo.co/read/1914245/indonesia-implements-regulations-for-kratom-export-trade)
  - **Quota:** Kepmendag 1522/2026 (signed 30 Jun 2026, effective 1 Jul 2026) sets kratom export rights at 25% of production capacity for 1 Jul–31 Dec 2026. It implements Permendag 23/2023 as amended by Permendag 12/2026. — [DDTC – Kepmendag 1522/2026](https://perpajakan.ddtc.co.id/en/legal-resource/central-tax-regulations/keputusan-menteri-perdagangan-1522-tahun-2026)
  - **Product form and domestic status:** Exports must be processed (crumbs or fine powder under 600 microns, lab-tested); raw leaves can no longer be exported. BPOM banned kratom in domestic traditional medicine and supplements in 2016. Volume was roughly 200–300 tonnes per month up to Apr 2026. — [Seasia, 20 Jun 2026](https://seasia.co/2026/06/20/why-indonesia-exports-tons-of-kratom-despite-the-domestic-ban) (secondary source)
  - Note: Seasia cites "Permendag 21 of 2025". This may be an error for 21/2024; unverified.
- **Earlier ban scope:** The earlier version of Permendag 22/2023 covered 398 HS codes in forestry, agriculture, subsidised fertilizer, mining, cultural heritage and metal scrap. Copper concentrate ≥15% Cu was banned from 1 Jun 2024. — [CNBC Indonesia, 31 Aug 2023](https://www.cnbcindonesia.com/news/20230831161623-4-467918/ini-dia-deretan-barang-haram-diekspor-cek-daftarnya)

### Inferences
Suggested labels for jastip/SME export items:

| Item | Suggested label |
|---|---|
| Raw rattan bundles; logs or rough-sawn timber; kayu jati/meranti planks | PROHIBITED |
| Finished rattan furniture, handicrafts, value-added wood carvings | ALLOWED. The ban is on raw forms only, and carvings are banned only "when log/sawn with no added value" |
| Antiques / benda cagar budaya ≥50 years (keris pusaka, old ceramics, archaeological items) | PROHIBITED |
| New replica keris | ALLOWED, but it is a bladed article that the destination may restrict |
| Kratom leaves, crumbs or powder >600 µm | PROHIBITED |
| Kratom powder ≤600 µm | RESTRICTED (ET/PE/LS + quota; not feasible for a jastip). The import side matters too: kratom is reportedly a controlled substance in South Korea [background, unverified] |
| Raw stones, sand, soil, minerals, gold bars, ore samples | PROHIBITED (export ban and postal ban) |
| Porang tubers, seeds or chips in raw form | PROHIBITED |
| Processed porang flour | Likely ALLOWED, subject to the conditions on form |
| Sarang burung walet | RESTRICTED (export documentation, health/quarantine certificate). Korea also imposes import conditions [background, unverified] |
| Subsidised urea fertilizer | PROHIBITED |
| Scrap metal | PROHIBITED |
| Gaharu (agarwood) | Excluded from the log ban but RESTRICTED. It is CITES Appendix II (Aquilaria/Gyrinops), so it needs a CITES permit (SATS-LN from KLHK) [background, unverified] |
| Coral, protected wildlife and parts (shells, turtle, pangolin, birds), arwana | PROHIBITED / RESTRICTED under CITES and UU 5/1990 as amended by UU 32/2024 [background, unverified] |

### Gaps
- **CITES and wildlife:** KLHK/BKSDA SATS-LN requirements for gaharu, coral, arwana and reptile-skin products were not retrieved. Gaharu's CITES appendix status and quota are unverified.
- **Cross-border cash:** Indonesian Customs requires reporting of cash ≥Rp100 million (PMK/PP 99/2016) [background, unverified]. This was not confirmed this session.
- **Quarantine for food exports:** Barantin (Badan Karantina Indonesia) export certificates for plant and animal products, e.g. walet nests to Korea, were not researched.
- Full current text of Permendag 23/2023 export-restricted ("barang yang diatur ekspornya") lists after Permendag 5/2026 and 12/2026 was not retrieved.
- Whether Permendag 6/2026 changed the kratom 600-micron threshold relative to Permendag 20/2024: the annex text is ambiguous per the fetch.

---

## Q5. Forwarder "restricted list" practice for liquids, powders, food and seasonings (sambal, kecap, minyak kayu putih)

### Takeaway
Sources show a consistent pattern:
- Commercially labelled, sealed food and seasonings are generally accepted (Korea Post accepts labelled commercial food; DHL/FedEx/UPS accept food via Korean forwarders).
- Homemade or unlabelled food and meat products are restricted or refused.
- Liquids must be leak-proof packed.
- Anything flammable (perfume, alcohol-based or volatile oils, possibly minyak kayu putih) is restricted in courier channels and prohibited in post.

### Cited Findings
- Korea Post: commercially sold finished food products with labels and brand markings can be sent. Homemade or arbitrarily packaged food needs a food manufacturing report. — [Yugacrew](https://www.yugacrew.com/crewletter/epost-ems-how-to-send-prohibited-items)
- Korean forwarder: food is not accepted via EMS/K-Packet/EMS Premium (EMS restriction on that forwarder's lanes), but is accepted via FedEx, DHL (no meat), UPS and Aramex. An MSDS may be required for some liquids and chemicals. — [DK Help Center](https://docs.channel.io/dkhelpcenter/en/articles/Prohibited-and-Restricted-Items--1a5dc7e6)
- Pos Indonesia: liquids require special protection to prevent leaks. — [Selular.ID](https://selular.id/2026/07/ini-syarat-ekspor-barang-lewat-layanan-pos-indonesia/)
- DHL ID: food and supplements require BPOM registration (Indonesian import side). Certain animal-derived ingredients face tight controls, and customs may ask for a certificate of analysis or SDS. — [DHL ID](https://www.dhl.com/discover/en-id/ship-with-dhl/start-shipping/restricted-items-shipping-guide)

### Inferences
Suggested labels:
- **ALLOWED:** sealed, factory-labelled dry snacks (keripik, kerupuk), instant noodles, coffee/tea, packaged spices (bumbu instan), chocolate, non-DG skincare.
- **RESTRICTED:** these need leak-proof double bagging or are channel-dependent.
  - Liquids and pastes: sambal botol, kecap, saus, terasi, rendang in a retort pouch, frozen food with ice packs.
  - Fine powders: may be flagged at X-ray. Unlabelled powders (jamu, herbal) are commonly held [background].
  - Minyak kayu putih, minyak telon and balsam: may need an SDS; flammability depends on flash point.
  - Supplements/medicines (prescription needed).
  - Meat-containing products (abon, rendang, dendeng): DHL Korea forwarder lanes refuse meat. Korean quarantine on meat products is likely strict [background, unverified].
- **PROHIBITED:** homemade food in unsealed containers via post; fresh meat, fresh fruit and plants without phytosanitary certificates [background]; alcohol-based items in post.

### Gaps
- No Indonesian forwarder's published restricted list (e.g. jastip forwarders, J&T Intl, Lion Parcel) was retrieved.
- Korean import rules on food and quarantine (MFDS/APQA) are outside this researcher's scope.
- Flash point and DG classification of minyak kayu putih (cajuput oil) were not verified.
