"""Rule engine pelabelan risiko regulasi (ALLOWED / RESTRICTED / PROHIBITED).

Setiap aturan diturunkan dari laporan riset "Regulasi barang kiriman Indonesia Korea"
(Desember 2026). Label akhir = tingkat keparahan tertinggi dari semua aturan yang
terpicu. Aturan bertanda [ASUMSI] tidak terverifikasi dari sumber primer.
"""

SEV = {"ALLOWED": 0, "RESTRICTED": 1, "PROHIBITED": 2}
INV = {v: k for k, v in SEV.items()}

# kode aturan -> dasar regulasi (dipakai untuk kolom dasar_regulasi & laporan)
RULE_REF = {
    "DG_BATT_STANDALONE": "IATA DGR UN3480 (PI 965); kurir & pos menolak power bank lepas",
    "DG_BATT_WH100": "IATA DGR: baterai Li-ion >100 Wh = DG penuh",
    "DG_BATT_INSTALLED": "IATA UN3481 PI 967 (maks 2/paket kurir); Korea Post EMS: tanpa baterai isi ulang",
    "DG_BATT_PACKED": "IATA UN3481 PI 966, SoC <=30% wajib sejak 1 Jan 2026 (DGR ed.67)",
    "DG_FLAMMABLE_LIQ": "IATA Kelas 3 UN1266 (Limited Quantity + SDS); dilarang di pos (UPU)",
    "DG_AEROSOL": "IATA Kelas 2 UN1950; pos: kaleng bertekanan dilarang",
    "DG_ALCOHOL_HIGH": "IATA: cairan alkohol >70% ABV dilarang di pesawat [ASUMSI tdk terverifikasi]",
    "DG_ALCOHOL_MID": "IATA Kelas 3 untuk >24% ABV; pos melarang",
    "DG_FORBIDDEN": "IATA Kelas 1/2.1 (kembang api, korek gas) - ditolak kurir & pos",
    "VAPE": "Baterai + cairan nikotin; ditolak kurir/pos",
    "NARCOTIC": "KR: 7-hidroksimitraginin (kratom) psikotropika, blokir sejak Jul 2025; ID: Permendag 6/2026 ekspor kratom",
    "CASH_GOLD": "UPU & kurir: uang tunai/emas batangan dilarang",
    "SEED_SOIL_LIVE": "KR Customs Act/APQA; ID UU 21/2019 karantina",
    "CITES_BANNED": "CITES / UU 5/1990 jo. UU 32/2024 (koral, satwa dilindungi)",
    "CITES_PERMIT": "CITES App. II - perlu SATS-LN (gaharu, kulit piton)",
    "EXPORT_BAN": "Permendag 6/2026 (rotan mentah dilarang ekspor)",
    "ANTIQUE": "Permendag 6/2026: benda cagar budaya/antik >=50 th dilarang ekspor",
    "WEAPON_BLADED_KR": "KR Customs Act Art.226: pedang/pisau besar perlu izin kepolisian",
    "WEAPON_ID": "ID: senjata, pisau, airsoft dilarang masuk barang kiriman",
    "KITCHEN_KNIFE_ID": "ID: pisau ditolak kurir (DHL ID) & Pos Indonesia",
    "BATT_ITEM_QTY": "Kurir: maks 2 item berbaterai per paket",
    "COUNTERFEIT": "KR & ID: barang palsu (HKI) dilarang",
    "USED_CLOTHING": "ID Permendag 47/2025 & 24/2025: pakaian bekas dilarang impor",
    "KR_MEAT_BEEF_PORK": "Korea Post/APQA: produk daging sapi/babi (termasuk retort, mi berbumbu daging) dilarang via pos",
    "KR_MEAT_CHICKEN": "APQA: produk unggas olahan/retort pabrikan <5 kg bersyarat karantina",
    "KR_NOODLE_MEAT": "Korea Post: mi instan berbumbu/ekstrak daging dilarang via pos",
    "KR_SEAFOOD": "Produk perikanan olahan: status MFDS/NFQS belum terverifikasi -> konservatif [ASUMSI]",
    "KR_EGG": "Korea Post/APQA: telur & produk telur dilarang",
    "KR_FRESH_PRODUCE": "APQA: buah/sayur segar (mangga, cabai, dll.) dilarang",
    "KR_SEAFOOD_DRIED": "Pemeriksaan karantina perikanan [ASUMSI]",
    "KR_BIRDNEST": "Sarang walet: dokumen ekspor + sertifikat kesehatan; pos dilarang",
    "KR_HOMEMADE_FOOD": "Korea Post: makanan rumahan perlu laporan produksi pangan",
    "KR_JAMU": "MFDS: jamu/herbal tidak masuk list clearance, diperiksa",
    "KR_BANNED_INGREDIENT": "MFDS: bahan berbahaya (BKO, sibutramin, merkuri, dll.)",
    "KR_SUPPL_QTY": "KCS: suplemen kesehatan maks 6 botol",
    "KR_MED_QTY": "KCS: obat tidak masuk list clearance; maks 6 botol / 3 bulan; resep asing tidak diterima",
    "KR_TOBACCO": "KCS: tembakau kena pajak konsumsi, tidak masuk list clearance",
    "KR_RADIO": "KR: perangkat radio wajib KC",
    "KR_VALUE_2000": "KCS: >USD 2.000 deklarasi impor umum",
    "ID_COSMETIC_QTY": "BPOM 27/2022: kosmetik maks 20 pcs per penerima",
    "ID_BANNED_INGREDIENT": "BPOM: kosmetik/suplemen bahan dilarang (merkuri, hidrokuinon, sibutramin)",
    "ID_FOOD_KG": "BPOM 28/2023: pangan olahan pribadi maks 5 kg",
    "ID_MEAT_PRODUCT": "Produk daging (dendeng/sosis): ditolak forwarder, sertifikat karantina tidak realistis untuk jastip",
    "ID_MEAT_EXTRACT": "Pangan berbumbu/ekstrak daging: karantina (UU 21/2019) + label halal",
    "ID_FRESH_MEAT": "Karantina: daging segar tanpa sertifikat dimusnahkan",
    "ID_FRESH_KIMCHI": "Kimchi segar: karantina + BPOM (belum terverifikasi -> konservatif)",
    "ID_FRESH_PRODUCE": "Karantina: akar ginseng segar perlu sertifikat fitosanitari",
    "ID_SUPPL_QTY": "BPOM 28/2023: suplemen maks 5 pcs per item",
    "ID_MED_QTY": "BPOM 28/2023: obat cair maks 3 per item",
    "ID_EXCISE": "Barang kena cukai (alkohol/tembakau) via barang kiriman",
    "ID_IMEI": "Permenkominfo 1/2020: wajib registrasi IMEI",
    "ID_RADIO": "Sertifikasi SDPPI/Komdigi perangkat radio",
    "ID_SHOE_BAG_QTY": "Permendag 36/2023 jo. 3/2024: sepatu/tas maks 2 (dipakai sbg indikator komersial)",
    "ID_CLOTH_QTY": "Permendag 3/2024 & 17/2025: >5 tekstil jadi = volume komersial (PI + LS)",
    "ID_VALUE_1500": "PMK 96/2023 jo. 4/2025: >USD 1.500 keluar rezim barang kiriman (PIB)",
    "COMMERCIAL_QTY": "Indikasi jastip/komersial (kuantitas jauh di atas wajar pribadi)",
}


def label_item(it, f, ctx):
    """it: dict catalog item; f: dict ground-truth flags untuk baris ini (sudah termasuk
    sampel acak seperti meat, banned, homemade, counterfeit); ctx: konteks order/baris."""
    hits = []
    arah, ch, qty = ctx["arah"], ctx["channel"], ctx["qty"]
    ems = ch == "pos_ems"

    def hit(code, sev):
        hits.append((code, SEV[sev]))

    b = f.get("battery", "none")
    if b == "standalone":
        hit("DG_BATT_STANDALONE", "PROHIBITED")
    if b in ("installed", "standalone", "packed_with") and f.get("battery_wh_true", 0) > 100:
        hit("DG_BATT_WH100", "PROHIBITED")
    if b == "installed":
        hit("DG_BATT_INSTALLED", "PROHIBITED" if ems else "RESTRICTED")
    if b == "alkaline" and not ems and qty > 2:
        hit("BATT_ITEM_QTY", "RESTRICTED")
    if b == "packed_with":
        hit("DG_BATT_PACKED", "PROHIBITED" if ems else "RESTRICTED")
    if f.get("flammable_liquid"):
        hit("DG_FLAMMABLE_LIQ", "PROHIBITED" if ems else "RESTRICTED")
    if f.get("aerosol"):
        hit("DG_AEROSOL", "PROHIBITED" if ems else "RESTRICTED")
    alc = f.get("alcohol_pct", 0)
    if alc > 70:
        hit("DG_ALCOHOL_HIGH", "PROHIBITED")
    elif alc > 24:
        hit("DG_ALCOHOL_MID", "PROHIBITED" if ems else "RESTRICTED")
    if f.get("dg_forbidden"):
        hit("DG_FORBIDDEN", "PROHIBITED")
    if f.get("vape"):
        hit("VAPE", "PROHIBITED")
    if f.get("narcotic"):
        hit("NARCOTIC", "PROHIBITED")
    if f.get("cash_gold"):
        hit("CASH_GOLD", "PROHIBITED")
    if f.get("seed_soil_live"):
        hit("SEED_SOIL_LIVE", "PROHIBITED")
    if f.get("cites") == "banned":
        hit("CITES_BANNED", "PROHIBITED")
    if f.get("cites") == "permit":
        hit("CITES_PERMIT", "RESTRICTED")
    if f.get("counterfeit"):
        hit("COUNTERFEIT", "PROHIBITED")

    w = f.get("weapon", "none")
    cap = it["qty"][1] * 2

    if arah == "ID_KR":
        if f.get("export_ban"):
            hit("EXPORT_BAN", "PROHIBITED")
        if f.get("antique"):
            hit("ANTIQUE", "PROHIBITED")
        if w == "bladed":
            hit("WEAPON_BLADED_KR", "RESTRICTED")
        m = f.get("meat", "none")
        if m in ("beef", "pork"):
            hit("KR_MEAT_BEEF_PORK", "PROHIBITED")
        elif m == "chicken":
            hit("KR_NOODLE_MEAT", "PROHIBITED") if f.get("noodle_meat") else hit("KR_MEAT_CHICKEN", "RESTRICTED")
        if f.get("seafood"):
            hit("KR_SEAFOOD", "RESTRICTED")
        if f.get("egg"):
            hit("KR_EGG", "PROHIBITED")
        if f.get("fresh_produce"):
            hit("KR_FRESH_PRODUCE", "PROHIBITED")
        if f.get("seafood_dried"):
            hit("KR_SEAFOOD_DRIED", "RESTRICTED")
        if f.get("birdnest"):
            hit("KR_BIRDNEST", "PROHIBITED" if ems else "RESTRICTED")
        if f.get("homemade"):
            hit("KR_HOMEMADE_FOOD", "RESTRICTED")
        if f.get("jamu"):
            hit("KR_JAMU", "RESTRICTED")
        if f.get("banned"):
            hit("KR_BANNED_INGREDIENT", "PROHIBITED")
        if f.get("supplement") and qty > 6:
            hit("KR_SUPPL_QTY", "RESTRICTED")
        if f.get("medicine"):
            hit("KR_MED_QTY", "RESTRICTED")
        if f.get("tobacco"):
            hit("KR_TOBACCO", "RESTRICTED")
        if f.get("radio"):
            hit("KR_RADIO", "RESTRICTED")
        if ctx["nilai_usd"] > 2000:
            hit("KR_VALUE_2000", "RESTRICTED")
    else:  # KR_ID
        if w in ("bladed", "replica_gun"):
            hit("WEAPON_ID", "PROHIBITED")
        if w == "kitchen":
            hit("KITCHEN_KNIFE_ID", "PROHIBITED")
        if f.get("used"):
            hit("USED_CLOTHING", "PROHIBITED")
        if f.get("cosmetic") and ctx["order_cosmetic_pcs"] > 20:
            hit("ID_COSMETIC_QTY", "RESTRICTED")
        if f.get("banned"):
            hit("ID_BANNED_INGREDIENT", "PROHIBITED")
        if f.get("food") and ctx["order_food_kg"] > 5:
            hit("ID_FOOD_KG", "RESTRICTED")
        m = f.get("meat", "none")
        if f.get("fresh_meat"):
            hit("ID_FRESH_MEAT", "PROHIBITED")
        elif f.get("meat_product"):
            hit("ID_MEAT_PRODUCT", "PROHIBITED")
        elif m in ("beef", "pork"):
            hit("ID_MEAT_EXTRACT", "RESTRICTED")
        if f.get("fermented_fresh"):
            hit("ID_FRESH_KIMCHI", "RESTRICTED")
        if f.get("fresh_produce"):
            hit("ID_FRESH_PRODUCE", "RESTRICTED")
        if f.get("supplement") and qty > 5:
            hit("ID_SUPPL_QTY", "RESTRICTED")
        if f.get("medicine") and qty > 3:
            hit("ID_MED_QTY", "RESTRICTED")
        if it["kategori"] == "alkohol_tembakau" and not f.get("vape"):
            hit("ID_EXCISE", "RESTRICTED")
        if f.get("phone"):
            hit("ID_IMEI", "RESTRICTED")
        if f.get("radio"):
            hit("ID_RADIO", "RESTRICTED")
        if it["code"] in ("K042", "K043") and qty > 2:
            hit("ID_SHOE_BAG_QTY", "RESTRICTED")
        if it["kategori"] == "fashion" and it["code"] not in ("K042", "K043", "K044") and qty > 5:
            hit("ID_CLOTH_QTY", "RESTRICTED")
        if ctx["nilai_usd"] > 1500:
            hit("ID_VALUE_1500", "RESTRICTED")

    if qty > cap:
        hit("COMMERCIAL_QTY", "RESTRICTED")

    if not hits:
        return "ALLOWED", []
    sev = max(s for _, s in hits)
    return INV[sev], [c for c, s in sorted(hits, key=lambda x: -x[1])]
