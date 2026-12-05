# South Korea import rules for parcels / courier goods from Indonesia (jastip / forwarder context) — research notes, as of 3 Dec 2026

Notes compiled 2026-12-03. Source dates are given inline where known. Korean government pages often carry no revision date, so check figures against UNI-PASS / customs.go.kr before relying on them in production.

---

## Q1. Duty-free threshold, list clearance vs general clearance, PCCC

### Takeaway
Personal-use goods with a customs value of **USD 150 or less** are exempt from duty and VAT. The limit is **USD 200 for US-origin goods only**, so Indonesian goods always use USD 150. Above the limit, duty and VAT apply to the **full** value, not just the excess. Food, alcohol, tobacco, health supplements, medicines, herbal medicines, quarantine items, wildlife products and IP-suspect goods are **excluded from list clearance** (목록통관) whatever their value. A PCCC (개인통관고유부호) is needed for list clearance. From **15 Aug 2026**, a one-time authentication number is being added on top of the PCCC for 해외직구.

### Cited Findings
- **List Import Declaration** (목록통관): personal-use or commercial-sample goods ≤ USD 150 (USD 200 for goods from the US). **Simplified Import Declaration**: USD 150–2,000 (US: 200–2,000), and prohibited goods are not eligible. **General Import Declaration**: > USD 2,000 plus all excluded goods. — [KCS English, Express cargo clearance (no date on page)](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- Personal goods with a total customs value of USD 150 or less, *including shipping*, are exempt from customs duty and VAT. **Tobacco consumption tax and individual consumption tax still apply.** Above USD 150, duty and VAT are charged on the full customs value. International freight and insurance can be excluded only if "clearly distinguished from the other costs." — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- Korea Policy Briefing (KCS, **8 Jan 2026**): the limit is US$150, or US$200 for US goods. The item value includes overseas taxes, domestic shipping in the sending country and insurance. Above the limit there is no deduction, and duty applies to goods + freight + insurance. — [korea.kr 2026-01-08](https://m.korea.kr/news/policyNewsView.do?newsId=148957712)
- **Excluded from list clearance** (general declaration required even when ≤ USD 150):
  - drugs and medicinal herbs
  - wild animal products
  - agricultural, fishery and livestock products subject to quarantine
  - health supplements and foods
  - IP-suspected goods
  - alcoholic beverages and tobacco
  - certain cosmetics (placenta or steroid-containing, harmful, or with unidentified ingredients)
  - goods with corrected manifests or inaccurate details
  - goods needing customs confirmation under Art. 226 (firearms, swords, gunpowder, narcotics, etc.)

  — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- List clearance requires an invoice with consignor and consignee names, phone numbers and addresses, plus the goods' description, price and weight. It also requires the owner's resident registration number, for which the personal clearance code can substitute. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- The PCCC is issued through UNI-PASS by mobile phone authentication, accredited certificate or simplified authentication. Foreign importers may use their passport number, nationality and full name in place of the PCCC. — [FedEx Korea import clearance guideline (updated **2021-07-08**)](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- **Combined taxation (합산과세)** may apply in three cases:
  - goods on one air waybill
  - multiple shipments with the same entry date
  - goods from the same overseas supplier bought on the same date

  If the total exceeds the list-clearance limit, a formal declaration is required. Self-use goods totalling ≤ USD 150 remain exempt even under a formal declaration. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- **Business samples**: taxable (CIF) value ≤ USD 250 can be cleared by list. **Self-treatment drugs**: references to a USD 2,000 ceiling. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- **New from 15 Aug 2026** (launched with the e-commerce customs platform): when an e-commerce operator verifies a buyer's PCCC, the customs system issues a **one-time authentication number**. The import declaration is not accepted unless both match. The aim is to stop third parties using leaked PCCCs (명의도용). Rollout is sequential. The article does not say whether postal/EMS and courier channels are treated differently. — [조세금융신문, 31 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=206127)
- Also in H2 2026: **trademark-suspected small parcels under $2,000** move to a 3-step process instead of 7. — [조세금융신문, 31 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=206127)
- A tea retailer's help page says the limit is "1일 150$ 이하" (per day). Its example uses an exchange rate of 1,358.82 KRW (23 Oct 2024), about ₩203,823, and advises staying under about ₩180,000 per day. It claims **EMS shipments do not require a PCCC** (secondary source; may be outdated or channel-specific). — [Teahouse help (channel.io), c. 2024](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8)
- Customs value uses the KCS exchange rate in force on the import declaration date. KCS publishes the rate weekly (Friday, for the following week). — [Teahouse help](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8)

### Inferences
- For Indonesia→Korea there is no FTA-based de minimis uplift: the USD 200 figure is US-only. The working thresholds are **≤ USD 150 duty/VAT-free (personal use)**, **USD 150–2,000 simplified declaration**, and **> USD 2,000 general declaration**.
- Many typical jastip goods (Indonesian food, jamu, supplements, coffee/tea, sambal) are food or quarantine items. They therefore **cannot use list clearance even when cheap**: they go to general/simplified declaration and food/quarantine checks. For a risk model, "food" is at least a RESTRICTED-leaning feature, independent of value.
- Splitting one order into several parcels to stay under USD 150 is a known risk because of combined taxation. Repeated "personal use" imports by a reseller can be re-assessed (see Q2 Tax Tribunal case).

### Gaps
- I could not fetch the official Korean 자가사용 인정기준 table (KCS 고시 별표) directly. Item-level kg limits for agricultural goods (e.g., sesame, chili powder, ginseng) are therefore unverified.
- Whether the **EMS / postal channel** strictly requires a PCCC in 2026 (vs courier) is not confirmed by a primary source. The only claim found is a 2024 retailer page saying it is not needed.
- How the 2026 one-time PCCC authentication number applies to forwarder/jastip shipments where the shipper is not a registered e-commerce platform is not described.

---

## Q2. Quantity limits for personal-use imports (supplements, medicines, alcohol, tobacco, cosmetics)

### Takeaway
Two limits are confirmed by KCS (Jan 2026): **health functional foods up to 6 bottles per person** and **medicines up to 6 bottles / 3-month supply**. Foreign prescriptions are not accepted. Alcohol by parcel is limited to **1 bottle, ≤ 1 L, ≤ USD 150**: customs duty and VAT are exempt, but **liquor tax and education tax are still charged**. Tobacco parcels always pay tobacco consumption tax. The traveler allowances (USD 800, 2 L/USD 400 alcohol, 200 cigarettes, 100 ml perfume) apply only to hand luggage, **not to parcels**.

### Cited Findings
- **Health functional foods**: "1인당 최대 6병까지 자가사용 인정" (up to 6 bottles per person). **Medicines**: up to 6 bottles per person, based on a 3-month supply. Some ingredients need a doctor's prescription, and **foreign prescriptions are not accepted**. Reselling duty-exempt personal imports can be punished as smuggling or duty evasion under the Customs Act. — [Korea Policy Briefing / KCS, 8 Jan 2026](https://m.korea.kr/news/policyNewsView.do?newsId=148957712)
- **Tax Tribunal 2025관0099** (reported **21 Jul 2026**): a business operator imported **208 entries** of health functional foods, partly under third parties' names. Each entry met USD 150 / 6 bottles. Customs still re-assessed duty on **196 entries** after an April 2024 investigation, treating chat messages as evidence of resale. The tribunal held that meeting the 6-bottle limit per entry does not by itself prove personal use: total count, cumulative quantity and likely actual use are judged together. — [조세금융신문, 21 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=205901)
- **Alcohol by parcel / 해외직구** (YTN, **23 Nov 2022**):
  - Small-value exemption applies to **one bottle, up to 1 L, ≤ USD 150 including shipping**.
  - Under it, customs duty and VAT are waived, but **liquor tax + education tax remain** (about 33% for wine, about 93% for whisky).
  - Above it, full duties apply. Duty rates: beer 30%, wine 15%, whisky/vodka 20%, soju 30%. Liquor tax: beer ₩834.4/L, wine 30%, spirits 72%.
  - A second bottle arriving separately can trigger combined taxation.
  - Customs lets personal-use alcohol in without food quarantine.

  — [YTN 2022-11-23](https://www.ytn.co.kr/_ln/0103_202211231648333692)
- KCS: tobacco consumption tax and individual consumption tax are **not** covered by the USD 150 exemption. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- **Traveler (hand-carry) allowances, not parcels** (Taxwatch, **28 Aug 2026**):
  - USD 800 basic exemption
  - tobacco 200 cigarettes
  - liquor ≤ 2 L total and ≤ USD 400
  - perfume ≤ 100 ml
  - health supplements up to 6 bottles without import-requirement check
  - fresh produce and sausage need quarantine clearance even within USD 800

  Medicines were the item most often held at airports (15,818 cases), because of quantities beyond personal use. — [Taxwatch 2026-08-28](https://www.taxwatch.co.kr/article/tax/2026/08/28/0001)
- The KCS FAQ lists a question asking why "health functional foods containing **melatonin, yohimbine** etc. cannot be cleared". This confirms that such ingredients block clearance. — [KCS FAQ list](https://www.customs.go.kr/kcs/ad/crmcc/selectFaqListPage.do?cnslRlmCd=1&mi=2885)
- **Cosmetics**: excluded from list clearance if placenta- or steroid-containing, harmful, or with unidentified ingredients. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733). For imports, cosmetics need Korean labelling. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)

### Inferences
- Suggested labelling rules for parcels:

  | Item | Label |
  |---|---|
  | Supplements, ≤ 6 bottles, ≤ USD 150, no banned ingredient | ALLOWED (subject to food check) |
  | Supplements, > 6 bottles | RESTRICTED (needs formal food import / quarantine; seized or returned if not done) |
  | Supplements containing banned ingredients | PROHIBITED |
  | Medicines, ≤ 6 bottles / 3-month supply | RESTRICTED-leaning (needs general clearance; prescription-only ingredients blocked) |
  | Medicines, larger quantities | RESTRICTED → likely held |
  | Alcohol, 1 bottle ≤ 1 L ≤ USD 150 | ALLOWED but taxed (liquor + education tax) |
  | Alcohol, ≥ 2 bottles or > 1 L | RESTRICTED (full taxation, possible held) |

- The pattern of repeated "personal" shipments of the same product to many recipients is exactly what the Tax Tribunal case punishes. It is a business-model risk for a jastip SME, not only an item-level risk.

### Gaps
- No primary source for parcel-specific limits on **cosmetics** (often cited informally as "about 6–10 units"), **perfume** (parcels), or **tobacco** (parcel quantity; KCS only says tax applies). E-cigarette liquids are not covered either. I did not cite unverified numbers.
- The YTN alcohol figures date from 2022. Liquor tax rates for beer are indexed and change yearly.

---

## Q3. Agricultural / livestock / plant quarantine (APQA) by mail — which Indonesian foods are blocked

### Takeaway
By international mail, **most meat and meat products are not importable**. This explicitly includes **jerky, sausage, ham, beef-containing curry/soup and instant noodles containing meat**, as well as eggs and egg powder. Sterilized canned/retort meat products under 5 kg may pass, **except beef** (BSE rule). Many fresh tropical fruits (mango, papaya, citrus, lime, chili, eggplant), seeds, soil and live insects are banned. Dried products (spices, dried mushrooms, rice, beans, peanuts) are generally allowed after inspection. Rejected items are **returned at the recipient's cost or incinerated**.

### Cited Findings
- **Animal quarantine — not importable by international mail** (Korea Post EMS / APQA page, no date): "대부분의 육류, 육가공품, 동물성 성분이 포함된 있는 사료, 알 등은 국제우편으로 수입이 불가." This covers:
  - beef, pork, chicken, duck
  - **sausage, ham, jerky (육포)**
  - **curry or soup containing beef**
  - **instant noodles containing meat**
  - pet feed with animal ingredients
  - hatching/table eggs, egg white powder, egg powder
  - deer antler, bone, horn
  - **non-commercial (homemade) dairy**, and commercially made dairy **over 5 kg**

  — [Korea Post EMS – 동식물 검역 안내](https://ems.epost.go.kr/front.Info_07.postal)
- **Permitted with conditions by mail**:
  - commercially made dairy **< 5 kg**
  - **sterilized canned / bottled / retort meat products < 5 kg**, but **sterilized products containing beef are NOT allowed (BSE)**
  - dried agricultural products: ginseng, dried mushrooms, **spices**, pine nuts, dried dates, **peanuts, rice, beans**, dried peeled platycodon
  - wood products / packaging (excluding banned items)
  - stone, furniture, golf gear etc., which pass on-site inspection if free of soil and pests

  — [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)
- **Plant quarantine — not importable by mail**:
  - fresh **mango, lime, citrus, papaya**, apple, pear, **chili**, eggplant, pumpkin
  - potatoes, sweet potatoes, taro, unshelled walnuts, dried persimmons
  - **seeds**, grafts, cuttings, fruit-tree saplings
  - **soil**, plants with soil attached, live pests/pathogens, weed seeds, **live insects**

  — [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)
- **Consequences**: rejected mail is returned or destroyed. If the recipient gives no instructions, the quarantine officer **incinerates** it. A return must be applied for through APQA, with the recipient checking the destination and cost. Recipients are advised to stop the sender before dispatch. The Animal and Plant Quarantine Acts set fines and prison terms for repeated import of banned goods and for false or non-declaration. — [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)
- **Tea** is subject to plant quarantine. EMS uses a different quarantine process from express couriers (Incheon International Postal Logistics Center plant quarantine team). — [Teahouse help](https://docs.channel.io/teahouse/ko/articles/%ED%86%B5%EA%B4%80-%EB%B0%8F-%EA%B2%80%EC%97%AD-779067a8)
- **Traveler fines for ASF-country pork** (State Council approval, **29 May 2019**), covering pork including processed products from African swine fever-affected countries: **₩5m (1st), ₩7.5m (2nd), ₩10m (3rd+)**. The article covers hand luggage only, not mail. — [뉴스토마토 2019-05-29](https://newstomato.com/ReadNews.aspx?no=898480)
- Summer 2025 traveler season: 23,801 cases (34 t) of prohibited agricultural products and 12,019 cases (12 t) of livestock products were destroyed. — [Taxwatch 2026-08-28](https://www.taxwatch.co.kr/article/tax/2026/08/28/0001)
- FedEx guideline: plant quarantine applies to plants, seeds, logs and processed wood. Animal products need animal quarantine. Prohibited items include **soil, living pests**, animal pathogens and **beef from cattle over 30 months** (BSE). — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)

### Inferences (proposed labels for typical Indonesian jastip goods; my mapping of the rules above, not an official list)

| Item | Proposed label | Reason |
|---|---|---|
| Rendang (beef), homemade or vacuum-packed | **PROHIBITED** | meat product; beef excluded even if sterilized |
| Rendang in commercial retort/can (beef) | **PROHIBITED** | sterilized beef products are explicitly not allowed |
| Chicken rendang / opor / gulai ayam in commercial retort or can, < 5 kg | RESTRICTED | sterilized non-beef meat < 5 kg allowed after quarantine |
| Abon sapi / abon ayam (meat floss), dendeng (jerky) | **PROHIBITED** | jerky / meat products, not sterilized retort |
| Sosis, bakso, nugget (frozen/chilled) | **PROHIBITED** | sausage / ham / meat products |
| Indomie / instant noodles whose seasoning contains meat or meat extract (e.g., beef/chicken flavour) | **PROHIBITED** by mail (often seized) | "instant noodles containing meat" listed explicitly; vegetarian / no-meat-ingredient variants → ALLOWED/RESTRICTED |
| Kerupuk udang / ikan (shrimp or fish crackers, dried, commercial) | ALLOWED/RESTRICTED (food check) | seafood is not on the mail ban list; still food, so no list clearance |
| Kerupuk / emping (plant-based, commercial) | ALLOWED | processed dried food |
| Sambal (commercial jar), no meat | ALLOWED/RESTRICTED (food) | processed condiment; sambal containing meat/beef (e.g., sambal daging) → PROHIBITED |
| Terasi / ikan asin / ebi (dried seafood) | RESTRICTED | food check; not listed as banned |
| Kopi bubuk / roasted coffee, teh (tea) | ALLOWED/RESTRICTED | tea is subject to plant quarantine; processed coffee is normally fine; green (unroasted) coffee beans → RESTRICTED (plant quarantine) |
| Spices (dried, e.g., rempah, bumbu kering) | ALLOWED (after inspection) | dried spices permitted |
| Bumbu instan with meat/beef extract | RESTRICTED → PROHIBITED if beef | animal ingredient |
| Rice (beras), beans, peanuts | ALLOWED (inspection) | listed as permitted dried agricultural products |
| Fresh mango, manggis, salak, durian, chili, lime, papaya, fresh vegetables | **PROHIBITED** by mail | fresh fruit/veg ban (mango, papaya, citrus, lime, chili explicitly) |
| Seeds, bibit, plants with soil, live plants | **PROHIBITED** | seeds / soil / plants for planting |
| Eggs, telur asin (salted eggs), egg powder | **PROHIBITED** | eggs and egg products banned by mail |
| Homemade dairy, > 5 kg dairy | PROHIBITED / RESTRICTED | dairy rules |
| Milk powder / candy with dairy, commercial, < 5 kg | ALLOWED/RESTRICTED | commercial dairy < 5 kg permitted |

- **ASF (African swine fever)**: Indonesia has reported ASF since 2019 (background knowledge, not verified in this session). Pork products from Indonesia should be labelled PROHIBITED: by mail they fall under the meat ban anyway, and ASF-country pork carries heavy traveler fines.

### Gaps
- I did not confirm a primary APQA (qia.go.kr) list naming Indonesia as an ASF-affected or FMD/HPAI-affected country, or an Indonesia-specific meat import ban. The mail rule applies to all origins anyway.
- No primary source for whether **Indomie** specifically is seized. The rule mentions instant noodles containing meat, and enforcement depends on the seasoning ingredient list.
- Seafood rules for mail (dried shrimp, salted fish) were not found on the APQA mail page. Fishery products fall under MFDS / NFQS rather than APQA, and this is unverified.

---

## Q4. MFDS rules: food for personal use, banned ingredients in overseas direct purchase, herbal medicine / jamu

### Takeaway
MFDS and KCS jointly block overseas-purchased foods containing narcotics, drug ingredients or ingredients barred from food. A public list of about 3,800 hazardous products is kept on Food Safety Korea's "해외직구식품 올바로" page. Supplements with melatonin, yohimbine, sildenafil/tadalafil, steroids/SARMs, cannabis compounds, kanna or psilocin are blocked. **7-hydroxymitragynine (a kratom alkaloid) was designated a border-block ingredient in July 2025** and is already a psychotropic under the Narcotics Control Act. Jamu or herbal products making medicinal claims, or containing drug ingredients, are high-risk.

### Cited Findings
- KCS tests (released **19 Nov 2026**, Q3 2026 purchases): **95 of 139 (68.3%)** overseas health products contained harmful ingredients.
  - **9 contained narcotics**: cannabis compounds, **kanna (mesembrine)**, psilocin (mushroom product); three of these were gummies.
  - **54 contained drug ingredients**, including **melatonin and citrulline**.
  - **32 contained ingredients barred from food**, 13 of them with **sildenafil or tadalafil**.
  - 4 muscle products contained methandienone, stanozolol and **SARMs**.
  - **Yohimbine** is named, and so is N,N-dimethylphenethylamine.
  - Customs blocks the sales pages and expands joint inspections with MFDS. The block list is hosted on foodsafetykorea.go.kr.

  — [Korea Policy Briefing press release, 19 Nov 2026](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156789959)
- **Kratom**: MFDS newly designated **7-hydroxymitragynine** (an alkaloid in kratom, *Mitragyna speciosa*) as an ingredient to block at the border, targeting supplements, gummies and drink mixes. The article states it is already "마약류관리법에 따라 향정신성의약품으로 지정". MFDS keeps a list of about **3,800 hazardous products** on the 식품안전나라 "해외직구식품 올바로" page. — [Dailypharm, 25 Jul 2025](https://m.dailypharm.com/user/news/3707)
- The KCS FAQ asks why health functional foods with **melatonin or yohimbine** cannot be cleared. — [KCS FAQ](https://www.customs.go.kr/kcs/ad/crmcc/selectFaqListPage.do?cnslRlmCd=1&mi=2885)
- Food imports require an import declaration and possibly food inspection through MFDS. Commercial importers must register. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- Medicinal herbs and drugs are excluded from list clearance. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- KCS advises consumers to check product ingredients on 식품안전나라, warning about endocrine disruptors and carcinogens. — [korea.kr 2026-01-08](https://m.korea.kr/news/policyNewsView.do?newsId=148957712)
- Food Safety Korea block-list page: [foodsafetykorea.go.kr 해외직구 위해식품](https://www.foodsafetykorea.go.kr/portal/fooddanger/foodDirectImportView.do) (not fetched; URL from search results)

### Inferences
- Proposed labels:

  | Item | Label |
  |---|---|
  | Kratom leaf / powder / capsules / "kratom tea" | **PROHIBITED** (7-OH-mitragynine is a psychotropic and border-blocked; treat the whole plant as blocked) |
  | Jamu sachets / pills with BKO (bahan kimia obat, e.g., sildenafil, dexamethasone, phenylbutazone, sibutramine) | **PROHIBITED** |
  | Traditional jamu (herbal powder, e.g., kunyit asam, beras kencur), commercial, small quantity | RESTRICTED (medicinal herb → no list clearance, food/drug check) |
  | Tolak Angin and similar OTC herbal medicine | RESTRICTED (medicine; ≤ 6 bottles / 3-month supply) |
  | Slimming / "pelangsing" products | PROHIBITED-leaning (high sibutramine/drug-ingredient risk) |
  | Melatonin or yohimbine products | PROHIBITED |
  | CBD / hemp products | PROHIBITED (cannabis compounds flagged as narcotics) |

- Indonesian BPOM-registered status does **not** carry over to Korea. MFDS approval and ingredient lists govern.

### Gaps
- The MFDS list of ingredients banned for 해외직구 was not fetched in full. Sibutramine is not named in the Nov 2026 release (it is widely known to be on MFDS lists, but unverified here).
- I found no source on whether **kratom leaf itself** (vs the 7-OH alkaloid) is a scheduled narcotic in Korea. Mitragynine status is unverified.
- No Korean source specifically on Indonesian **jamu**.

---

## Q5. Prohibited / controlled goods: narcotics, weapons, counterfeits, obscene and security material, CITES, currency, radio / KC, e-cigarettes, lithium batteries

### Takeaway
Under the Customs Act, the following are absolutely prohibited:
- material disrupting the constitutional order or public morals (obscene, subversive)
- goods for espionage or leaking government information
- counterfeit currency or securities
- (via quarantine law) soil, live pests and BSE-risk beef

Firearms, swords, gunpowder and narcotics need Art. 226 confirmation. Counterfeit / IP-suspect goods are held. CITES species (python and crocodile leather, coral, orchids, caviar, agarwood, etc.) need CITES permits. Radio equipment needs conformity assessment (KC), and children's products need KC certification.

### Cited Findings
- **Prohibited items** (Customs Act Art. 234, as summarized by FedEx):
  - publications, films etc. disrupting the constitutional order or public morals
  - goods for leaking government information or espionage
  - counterfeit or forged currency, bonds or securities

  FedEx also lists, from other laws: soil, living pests and plants with prohibited items; animal pathogens; beef over 30 months (BSE); talc with ≥ 1% asbestos. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- **Art. 226 confirmation items** (firearms, swords, gunpowder, narcotics etc.) are excluded from list clearance. Express cargo gets **100% X-ray inspection** and random checks. False price declarations or illegal import of prohibited items may be punished under the Customs Act. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- **CITES**: examples given are **crocodile and python leather, ivory, coral, orchids, caviar**. A CITES import permit (Korea) and a CITES export licence (exporting country) are needed. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- KCS–wildlife agencies joint enforcement (**31 Mar 2025**): 1,145 Appendix I species are barred from commercial trade. Scientific names are required on import declarations. Penalties apply under both the Customs Act and the Wildlife Protection Act. Smuggling cases: 10 (2020), 7 (2021), 35 (2022), 45 (2023), 31 (2024). — [Asia Economy, 31 Mar 2025](https://view.asiae.co.kr/en/article/2025033110101885679)
- **Wild animal products** are excluded from list clearance. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733)
- **Radio / electronics**: broadcasting and communication equipment requires conformity assessment, or an exemption applied for through UNI-PASS. Electrical products need safety certification. **Children's products** (toys, infant clothing, car seats) need KC certification or supplier conformity confirmation. **Chemicals** are checked under the Chemical Substances Control Act. **High-risk pathogens** need Ministry of Health and Welfare permission. — [FedEx guideline 2021](https://www.fedex.com/content/dam/fedex/apac-asia-pacific/downloads/fedex-import-clearance-guideline-en-kr.pdf)
- **IP / counterfeit**: IP-suspected goods are excluded from list clearance. — [KCS English](https://www.customs.go.kr/english/cm/cntnts/cntntsView.do?cntntsId=2733). From H2 2026, trademark-suspect parcels < $2,000 go through a 3-step procedure. — [조세금융신문, 31 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=206127)
- **Narcotics / cannabis / kratom alkaloid**: see Q4. — [korea.kr 19 Nov 2026](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156789959); [Dailypharm 25 Jul 2025](https://m.dailypharm.com/user/news/3707)
- **Personal data / KCS pre-notification**: a 24 Aug 2026 headline says 해외직구 order information is to be sent directly to KCS to block tax evasion and drug smuggling. — [MTN, 24 Aug 2026 (headline only, not fetched)](https://news.mtn.co.kr/news-detail/2026082414484369130)

### Inferences (proposed labels; my mapping, not an official list)
- **PROHIBITED**:
  - narcotics, cannabis/CBD, kratom, psilocybin
  - counterfeit branded goods (bags, shoes, watches)
  - obscene material
  - North Korea / subversive propaganda
  - counterfeit currency
  - soil, live insects, seeds
  - bird's nest (sarang walet) with animal-quarantine status → PROHIBITED-leaning by mail (animal product; see Gaps)
  - ivory
  - live animals
- **RESTRICTED** (permit or certification):
  - firearms, replica guns, swords, large knives, crossbows, gunpowder, fireworks (Art. 226 / police permit)
  - CITES goods: python or crocodile leather bags, agarwood/gaharu (*Aquilaria* spp. are CITES App. II), coral, orchids
  - walkie-talkies, Bluetooth / radio devices (KC / conformity)
  - children's toys (KC)
  - medicines, cosmetics with special ingredients
  - e-cigarette devices
- **Kitchen knives** and ordinary tools: generally ALLOWED, unless they are blades/swords above the controlled length (threshold unverified).

### Gaps
- Not verified from a primary source in this session:
  - **lithium battery** rules for inbound mail. Korea Post's prohibited-items page (ems.epost.go.kr Introduction04) blocks robots. UPU/IATA practice usually allows batteries **installed in equipment** (limited Wh / number of cells) and prohibits **loose/spare lithium batteries and power banks** in airmail.
  - **e-cigarette nicotine liquid** limits for parcels
  - **currency** limits by mail
  - the **knife / replica gun** length thresholds (Korean Firearms, Swords Act)
  - CITES/quarantine status of **edible bird's nest from Indonesia**. Korea has historically allowed it only from approved facilities and countries via formal import; the status for parcels is unverified.
- The Korea Post outbound/inbound prohibited list (UPU list for Korea, Rep.) was not retrieved.

---

## Q6. Penalties, consequences and typical rejection reasons

### Takeaway
Typical outcomes are:
- **hold** pending documents or general declaration
- **return to sender** (at the recipient's or shipper's cost)
- **destruction / incineration** (quarantine items)
- **tax re-assessment** for disguised commercial imports
- **fines or prosecution** (smuggling, quarantine violations, narcotics)

### Cited Findings
- Quarantine-rejected mail is returned or destroyed. With no instruction from the recipient it is incinerated. The quarantine laws set fines and prison terms for repeated or false declarations. — [Korea Post EMS](https://ems.epost.go.kr/front.Info_07.postal)
- Reselling duty-exempt personal imports can be punished as smuggling or duty evasion. — [korea.kr 2026-01-08](https://m.korea.kr/news/policyNewsView.do?newsId=148957712)
- Disguised commercial imports split into many "personal" entries (208 entries, partly in others' names) were re-assessed on 196 entries, and the tribunal upheld this. — [조세금융신문, 21 Jul 2026](https://www.tfmedia.co.kr/mobile/article.html?no=205901)
- Traveler fines for ASF-country pork: ₩5m / ₩7.5m / ₩10m. — [뉴스토마토 2019](https://newstomato.com/ReadNews.aspx?no=898480)
- Medicines held mainly for exceeding personal-use quantities. Tobacco is the top item held for exceeding the allowance (13,392 cases), and liquor had 2,845 cases (traveler context). — [Taxwatch 2026-08-28](https://www.taxwatch.co.kr/article/tax/2026/08/28/0001)
- KCS seized 190,000 illegal overseas direct-purchase items (estimated ₩46.8bn), including TVs. — [Asia Economy, 14 Dec 2020 (headline only)](https://www.asiae.co.kr/en/article/2020121410015466960)

### Inferences
- Common rejection reasons for an Indonesian jastip parcel, in rough order of likelihood:
  1. meat or animal ingredient in food (rendang, abon, Indomie with meat seasoning, sausage)
  2. fresh fruit, vegetables or seeds
  3. supplements, jamu or slimming products with banned drug ingredients
  4. quantities over 6 bottles, or repeated shipments implying resale
  5. missing or mismatched PCCC (and from Aug 2026 the one-time authentication number)
  6. undervaluation or split shipments → combined taxation
  7. counterfeit branded goods
  8. CITES items (python leather, agarwood, coral)
  9. loose lithium batteries / power banks rejected by the carrier at origin

### Gaps
- Exact Customs Act fine amounts for smuggling / false declaration (e.g., Art. 269–276) were not retrieved.
- No APQA statistics specific to Indonesia-origin parcels were found.
