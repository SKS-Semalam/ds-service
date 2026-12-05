"""Katalog barang sintetis Go Saudagar (koridor Indonesia <-> Korea Selatan).

Setiap item punya atribut "ground truth" (flags) yang dipakai rule engine
(src/rules.py) untuk menentukan label regulasi. Harga dalam IDR per satuan,
berat dalam kg per satuan. Harga/berat adalah asumsi pasar wajar (bukan data
resmi) dan didokumentasikan di data dictionary.

Kolom arah: ID_KR = dikirim dari Indonesia ke Korea, KR_ID = sebaliknya, BOTH.
"""

ITEMS = []


def I(code, nama, aliases, kat, arah, price, wt, unit, qty, w=1.0, tags=(), **flags):
    ITEMS.append(dict(code=code, nama=nama, aliases=aliases, kategori=kat, arah=arah,
                      price=price, wt=wt, unit=unit, qty=qty, w=w, tags=set(tags), flags=flags))


# ---------------------------------------------------------------- ID -> KR: makanan
I("F001", "rendang sapi kemasan", ["rendang sapi", "rendang daging", "rendang kaleng", "rendang padang"],
  "makanan_minuman", "ID_KR", (60e3, 120e3), 0.25, "pack", (1, 5), 3.0, ("lebaran",), food=True, meat="beef")
I("F002", "rendang ayam kemasan", ["rendang ayam", "rendang ayam retort"], "makanan_minuman", "ID_KR",
  (45e3, 90e3), 0.25, "pack", (1, 5), 1.2, ("lebaran",), food=True, meat="chicken")
I("F003", "abon sapi", ["abon", "abon sapi pedas", "abon daging"], "makanan_minuman", "ID_KR",
  (35e3, 70e3), 0.15, "pack", (1, 6), 2.0, ("lebaran",), food=True, meat="beef")
I("F004", "dendeng balado", ["dendeng", "dendeng sapi", "dendeng batokok"], "makanan_minuman", "ID_KR",
  (55e3, 110e3), 0.2, "pack", (1, 4), 1.2, ("lebaran",), food=True, meat="beef")
I("F005", "bakso sapi frozen", ["bakso", "pentol sapi", "baso beku"], "makanan_minuman", "ID_KR",
  (40e3, 80e3), 0.5, "pack", (1, 4), 0.8, food=True, meat="beef")
I("F006", "sosis sapi", ["sosis", "sosis bakar", "sosis daging"], "makanan_minuman", "ID_KR",
  (30e3, 60e3), 0.3, "pack", (1, 4), 0.6, food=True, meat="beef")
I("F007", "mie instan goreng", ["indomi goreng", "mie goreng instan", "mi goreng", "indomie gr"],
  "makanan_minuman", "ID_KR", (3.2e3, 4e3), 0.09, "bks", (10, 80), 6.0, ("lebaran",), food=True, meat="none")
I("F008", "mie instan rasa soto ayam", ["mie soto", "indomi soto", "mi kuah soto ayam"], "makanan_minuman",
  "ID_KR", (3e3, 3.8e3), 0.08, "bks", (10, 40), 2.0, food=True, meat="chicken", noodle_meat=True)
I("F009", "mie instan rasa rendang", ["indomi rendang", "mie rasa rendang", "mi instan rendang"],
  "makanan_minuman", "ID_KR", (3.2e3, 4e3), 0.09, "bks", (10, 40), 2.0, food=True, meat="beef", noodle_meat=True)
I("F010", "kerupuk udang", ["kerupuk", "krupuk udang", "kerupuk sidoarjo"], "makanan_minuman", "ID_KR",
  (20e3, 60e3), 0.25, "pack", (1, 6), 3.0, ("lebaran",), food=True, seafood=True)
I("F011", "keripik singkong balado", ["keripik singkong", "kripik balado", "keripik pedas"],
  "makanan_minuman", "ID_KR", (15e3, 40e3), 0.2, "pack", (1, 8), 3.0, food=True)
I("F012", "keripik tempe", ["kripik tempe", "keripik tempe sagu"], "makanan_minuman", "ID_KR",
  (15e3, 35e3), 0.2, "pack", (1, 6), 1.5, food=True)
I("F013", "sambal botol", ["sambal", "sambel botol", "saus sambal", "sambal bawang"], "makanan_minuman",
  "ID_KR", (18e3, 45e3), 0.25, "btl", (1, 6), 3.0, food=True, liquid_ml=200, homemade_p=0.35)
I("F014", "sambal roa", ["sambel roa", "sambal ikan roa"], "makanan_minuman", "ID_KR", (40e3, 75e3), 0.2,
  "btl", (1, 4), 0.8, food=True, seafood=True, homemade_p=0.4)
I("F015", "kecap manis", ["kecap", "kecap botol", "kecap manis refill"], "makanan_minuman", "ID_KR",
  (12e3, 30e3), 0.6, "btl", (1, 4), 1.5, food=True, liquid_ml=520)
I("F016", "bumbu instan rendang", ["bumbu rendang", "bumbu racik", "bumbu instan"], "makanan_minuman",
  "ID_KR", (4e3, 12e3), 0.05, "sachet", (3, 20), 2.5, food=True)
I("F017", "kopi bubuk", ["kopi", "kopi tubruk", "kopi gayo", "kopi toraja"], "makanan_minuman", "ID_KR",
  (30e3, 120e3), 0.25, "pack", (1, 6), 2.5, food=True)
I("F018", "kopi sachet", ["kopi saset", "kopi instan", "kopi susu sachet"], "makanan_minuman", "ID_KR",
  (12e3, 30e3), 0.2, "renceng", (1, 10), 2.0, food=True)
I("F019", "teh celup", ["teh", "teh tubruk", "teh melati"], "makanan_minuman", "ID_KR", (6e3, 25e3), 0.1,
  "kotak", (1, 10), 1.5, food=True)
I("F020", "terasi", ["terasi udang", "belacan"], "makanan_minuman", "ID_KR", (8e3, 25e3), 0.1, "pack",
  (1, 5), 0.8, food=True, seafood=True)
I("F021", "ikan asin", ["ikan asin jambal", "teri medan", "ikan teri kering"], "makanan_minuman", "ID_KR",
  (30e3, 90e3), 0.25, "pack", (1, 4), 1.2, food=True, seafood_dried=True)
I("F022", "kue kering lebaran", ["nastar", "kastengel", "putri salju", "kue kering"], "makanan_minuman",
  "ID_KR", (60e3, 150e3), 0.5, "toples", (1, 6), 2.5, ("lebaran",), food=True, homemade_p=0.6)
I("F023", "dodol", ["dodol garut", "jenang", "wajik"], "makanan_minuman", "ID_KR", (20e3, 50e3), 0.3,
  "pack", (1, 5), 0.8, ("lebaran",), food=True, homemade_p=0.3)
I("F024", "bakpia", ["bakpia pathok", "bakpia jogja"], "makanan_minuman", "ID_KR", (30e3, 60e3), 0.4,
  "kotak", (1, 4), 0.8, food=True, homemade_p=0.2)
I("F025", "telur asin", ["telor asin", "telur bebek asin"], "makanan_minuman", "ID_KR", (4e3, 7e3), 0.07,
  "butir", (5, 30), 0.7, food=True, egg=True)
I("F026", "mangga segar", ["mangga", "mangga harum manis"], "makanan_minuman", "ID_KR", (20e3, 40e3), 0.4,
  "buah", (2, 10), 0.4, food=True, fresh_produce=True)
I("F027", "salak", ["salak pondoh", "buah salak"], "makanan_minuman", "ID_KR", (15e3, 30e3), 0.5, "kg",
  (1, 3), 0.3, food=True, fresh_produce=True)
I("F028", "cabai rawit segar", ["cabe rawit", "cabe segar", "lombok"], "makanan_minuman", "ID_KR",
  (40e3, 90e3), 0.25, "pack", (1, 4), 0.5, food=True, fresh_produce=True)
I("F029", "petai segar", ["pete", "petai", "jengkol"], "makanan_minuman", "ID_KR", (20e3, 50e3), 0.3,
  "ikat", (1, 4), 0.4, food=True, fresh_produce=True)
I("F030", "beras", ["beras pandan wangi", "beras premium"], "makanan_minuman", "ID_KR", (70e3, 90e3), 5.0,
  "karung", (1, 2), 0.3, food=True)
I("F031", "kacang bawang", ["kacang goreng", "kacang tanah", "kacang telur"], "makanan_minuman", "ID_KR",
  (15e3, 35e3), 0.25, "pack", (1, 5), 1.2, ("lebaran",), food=True)
I("F032", "gula aren", ["gula merah", "gula semut"], "makanan_minuman", "ID_KR", (15e3, 35e3), 0.5,
  "pack", (1, 4), 0.8, food=True)
I("F033", "madu hutan", ["madu", "madu murni"], "makanan_minuman", "ID_KR", (60e3, 180e3), 0.5, "btl",
  (1, 3), 0.6, food=True, liquid_ml=350)

# ---------------------------------------------------------------- ID -> KR: kesehatan, kosmetik
I("H001", "jamu tradisional sachet", ["jamu", "jamu sachet", "jamu kunyit asam", "jamu pegal linu"],
  "suplemen_obat", "ID_KR", (10e3, 40e3), 0.1, "kotak", (1, 8), 2.0, jamu=True, banned_p=0.04)
I("H002", "jamu pelangsing", ["teh pelangsing", "kapsul pelangsing herbal", "jamu langsing"],
  "suplemen_obat", "ID_KR", (60e3, 200e3), 0.1, "btl", (1, 4), 0.6, jamu=True, banned_p=0.45, slimming=True)
I("H003", "obat masuk angin herbal", ["tolak angin", "obat masuk angin", "antangin"], "suplemen_obat",
  "ID_KR", (20e3, 50e3), 0.1, "kotak", (1, 8), 2.0, medicine=True, liquid_ml=15)
I("H004", "obat warung", ["paracetamol", "obat flu", "obat sakit kepala", "promag"], "suplemen_obat",
  "ID_KR", (5e3, 20e3), 0.05, "strip", (2, 10), 1.8, medicine=True)
I("H005", "minyak kayu putih", ["kayu putih", "minyak telon", "minyak angin"], "suplemen_obat", "ID_KR",
  (15e3, 60e3), 0.15, "btl", (1, 6), 2.5, liquid_ml=60, flammable_liquid=True)
I("H006", "balsem", ["balsem gosok", "salep pegal"], "suplemen_obat", "ID_KR", (8e3, 25e3), 0.05, "pcs",
  (1, 6), 1.0, medicine=True)
I("H007", "vitamin lokal", ["vitamin c", "suplemen daya tahan", "multivitamin"], "suplemen_obat", "ID_KR",
  (30e3, 120e3), 0.1, "btl", (1, 10), 1.2, supplement=True, banned_p=0.01)
I("H008", "kratom bubuk", ["kratom", "daun kratom", "kratom powder", "purik"], "suplemen_obat", "ID_KR",
  (80e3, 300e3), 0.25, "pack", (1, 4), 0.35, narcotic=True)
I("H009", "antibiotik resep", ["amoxicillin", "obat resep dokter", "antibiotik"], "suplemen_obat", "ID_KR",
  (15e3, 60e3), 0.05, "strip", (1, 6), 0.5, medicine=True, rx=True)
I("C001", "skincare lokal", ["serum lokal", "toner lokal", "moisturizer lokal", "sunscreen lokal"],
  "kosmetik_perawatan", "ID_KR", (40e3, 180e3), 0.15, "pcs", (1, 8), 2.0, cosmetic=True, banned_p=0.01)
I("C002", "krim pemutih wajah", ["cream pemutih", "krim racikan", "cream glowing", "paket krim malam"],
  "kosmetik_perawatan", "ID_KR", (35e3, 150e3), 0.1, "pot", (1, 6), 0.6, cosmetic=True, banned_p=0.4,
  whitening=True)
I("C003", "lipstik lokal", ["lipstik", "lip cream", "liptint lokal"], "kosmetik_perawatan", "ID_KR",
  (30e3, 120e3), 0.03, "pcs", (1, 6), 1.2, cosmetic=True, brand="premium")
I("C004", "parfum lokal", ["parfum", "minyak wangi", "eau de parfum", "body mist"], "kosmetik_perawatan",
  "BOTH", (60e3, 350e3), 0.25, "btl", (1, 4), 1.5, cosmetic=True, liquid_ml=50, flammable_liquid=True,
  brand="premium")
I("C005", "kutek", ["cat kuku", "nail polish", "kutek peel off"], "kosmetik_perawatan", "ID_KR",
  (15e3, 60e3), 0.05, "btl", (1, 6), 0.6, cosmetic=True, liquid_ml=10, flammable_liquid=True)
I("C006", "deodoran spray", ["deodoran semprot", "body spray", "hair spray"], "bahan_kimia_aerosol", "BOTH",
  (25e3, 70e3), 0.2, "kaleng", (1, 4), 0.8, aerosol=True, liquid_ml=150)
I("C007", "sabun & sampo", ["sabun mandi", "sampo", "sabun batang"], "kosmetik_perawatan", "ID_KR",
  (10e3, 45e3), 0.3, "pcs", (1, 6), 1.2, cosmetic=True)

# ---------------------------------------------------------------- ID -> KR: fashion, budaya, lain
I("A001", "batik", ["kemeja batik", "kain batik", "batik tulis", "dress batik"], "fashion", "ID_KR",
  (80e3, 600e3), 0.3, "pcs", (1, 5), 2.5, ("lebaran",))
I("A002", "mukena", ["mukena katun", "mukenah", "mukena travel"], "fashion", "ID_KR", (90e3, 350e3), 0.5,
  "pcs", (1, 4), 1.8, ("lebaran",))
I("A003", "sarung", ["sarung tenun", "sarung wadimor", "sarung sholat"], "fashion", "ID_KR",
  (60e3, 250e3), 0.4, "pcs", (1, 5), 1.5, ("lebaran",))
I("A004", "hijab", ["jilbab", "kerudung", "pashmina", "bergo"], "fashion", "ID_KR", (25e3, 150e3), 0.1,
  "pcs", (1, 10), 2.5, ("lebaran",))
I("A005", "kebaya", ["kebaya modern", "kebaya brokat"], "fashion", "ID_KR", (150e3, 900e3), 0.5, "pcs",
  (1, 3), 0.6)
I("A006", "sajadah", ["sajadah travel", "sajadah turki"], "fashion", "ID_KR", (50e3, 200e3), 0.6, "pcs",
  (1, 3), 0.8, ("lebaran",))
I("A007", "sandal & sepatu lokal", ["sandal", "sepatu lokal", "sneakers lokal"], "fashion", "ID_KR",
  (80e3, 500e3), 0.8, "psg", (1, 4), 1.2)
I("B001", "kerajinan rotan", ["tas rotan", "keranjang rotan", "anyaman rotan"], "kerajinan_budaya",
  "ID_KR", (60e3, 400e3), 0.8, "pcs", (1, 4), 0.8)
I("B002", "rotan mentah", ["rotan batangan", "bahan rotan", "rotan asalan"], "kerajinan_budaya", "ID_KR",
  (50e3, 150e3), 3.0, "ikat", (1, 3), 0.1, export_ban=True)
I("B003", "ukiran kayu", ["patung kayu", "ukiran jepara", "hiasan kayu"], "kerajinan_budaya", "ID_KR",
  (100e3, 1.2e6), 1.5, "pcs", (1, 3), 0.6)
I("B004", "keris replika", ["keris", "keris hiasan", "souvenir keris"], "senjata_tajam", "ID_KR",
  (150e3, 900e3), 0.6, "pcs", (1, 2), 0.25, weapon="bladed")
I("B005", "keris pusaka antik", ["keris pusaka", "keris kuno", "keris sepuh"], "kerajinan_budaya", "ID_KR",
  (2e6, 25e6), 0.6, "pcs", (1, 1), 0.06, weapon="bladed", antique=True)
I("B006", "gaharu", ["kayu gaharu", "gaharu chip", "agarwood"], "kerajinan_budaya", "ID_KR", (300e3, 5e6),
  0.2, "pack", (1, 3), 0.12, cites="permit")
I("B007", "tas kulit ular piton", ["tas kulit ular", "dompet kulit piton", "tas python"], "fashion", "ID_KR",
  (500e3, 4e6), 0.6, "pcs", (1, 2), 0.12, cites="permit")
I("B008", "karang hias", ["koral", "terumbu karang", "karang laut kering"], "kerajinan_budaya", "ID_KR",
  (50e3, 500e3), 0.5, "pcs", (1, 4), 0.08, cites="banned")
I("B009", "sarang burung walet", ["sarang walet", "walet", "bird nest"], "makanan_minuman", "ID_KR",
  (800e3, 4e6), 0.1, "pack", (1, 3), 0.35, food=True, birdnest=True)
I("B010", "golok", ["parang", "golok sembelih", "karambit"], "senjata_tajam", "ID_KR", (80e3, 400e3), 0.6,
  "pcs", (1, 2), 0.2, weapon="bladed")
I("B011", "pisau dapur", ["pisau masak", "pisau sayur"], "peralatan_rumah", "BOTH", (30e3, 400e3), 0.2,
  "pcs", (1, 3), 0.6, weapon="kitchen")
I("B012", "buku & alquran", ["al quran", "buku agama", "novel", "buku cerita anak"], "lainnya", "ID_KR",
  (40e3, 250e3), 0.5, "pcs", (1, 5), 1.2)
I("B013", "mainan anak", ["mainan", "boneka", "mainan edukasi"], "lainnya", "ID_KR", (30e3, 250e3), 0.4,
  "pcs", (1, 5), 1.0)
I("B014", "mainan anak bertenaga baterai", ["mobil remote", "mainan rc", "robot mainan"], "lainnya",
  "ID_KR", (100e3, 500e3), 0.8, "pcs", (1, 3), 0.5, battery="installed", battery_wh=(5, 30))
I("T001", "rokok kretek", ["rokok", "kretek", "rokok filter", "dji sam soe"], "alkohol_tembakau", "ID_KR",
  (25e3, 40e3), 0.03, "bks", (1, 20), 1.6, tobacco=True)
I("T002", "korek api gas", ["korek", "korek gas", "mancis"], "bahan_kimia_aerosol", "BOTH", (3e3, 25e3),
  0.03, "pcs", (1, 5), 0.3, dg_forbidden=True)
I("T003", "kembang api", ["petasan", "kembang api tangan", "mercon"], "bahan_kimia_aerosol", "ID_KR",
  (20e3, 150e3), 0.3, "pack", (1, 5), 0.12, dg_forbidden=True)
I("T004", "benih tanaman", ["bibit cabe", "biji tanaman", "benih sayur"], "tanaman_hewan", "BOTH",
  (5e3, 40e3), 0.02, "pack", (1, 6), 0.25, seed_soil_live=True)
I("T005", "tanah & pupuk", ["tanah kompos", "pupuk", "media tanam"], "tanaman_hewan", "ID_KR",
  (15e3, 60e3), 1.0, "pack", (1, 3), 0.08, seed_soil_live=True)

# ---------------------------------------------------------------- KR -> ID: kosmetik & K-pop
I("K001", "serum korea", ["serum", "ampoule", "essence korea", "serum somebymi"], "kosmetik_perawatan",
  "KR_ID", (150e3, 450e3), 0.1, "pcs", (1, 8), 3.5, ("beauty_sale",), cosmetic=True, banned_p=0.005,
  brand="premium")
I("K002", "toner korea", ["toner", "skin toner", "toner pad"], "kosmetik_perawatan", "KR_ID",
  (120e3, 380e3), 0.25, "pcs", (1, 6), 3.0, ("beauty_sale",), cosmetic=True, banned_p=0.005)
I("K003", "sheet mask", ["masker wajah", "masker sheet", "mask pack"], "kosmetik_perawatan", "KR_ID",
  (10e3, 30e3), 0.03, "lbr", (5, 30), 3.0, ("beauty_sale",), cosmetic=True)
I("K004", "sunscreen korea", ["sunscreen", "sun cream", "sunblock korea", "suncream"], "kosmetik_perawatan",
  "KR_ID", (120e3, 300e3), 0.08, "pcs", (1, 6), 3.0, ("beauty_sale",), cosmetic=True)
I("K005", "sunscreen spray", ["sun spray", "sunscreen semprot", "spray sunblock"], "bahan_kimia_aerosol",
  "KR_ID", (150e3, 320e3), 0.2, "kaleng", (1, 4), 0.9, ("beauty_sale",), aerosol=True, liquid_ml=180)
I("K006", "cushion & makeup", ["cushion", "bb cushion", "lip tint", "eyeshadow palette"], "kosmetik_perawatan",
  "KR_ID", (150e3, 550e3), 0.1, "pcs", (1, 6), 2.5, ("beauty_sale",), cosmetic=True, brand="premium")
I("K007", "krim whitening korea", ["whitening cream", "krim pencerah", "tone up cream"],
  "kosmetik_perawatan", "KR_ID", (120e3, 400e3), 0.1, "pcs", (1, 6), 0.8, ("beauty_sale",), cosmetic=True,
  banned_p=0.06, whitening=True)
I("K008", "album kpop", ["album", "album bts", "album seventeen", "photobook"], "merchandise", "KR_ID",
  (250e3, 450e3), 0.6, "pcs", (1, 5), 3.0, ("kpop",))
I("K009", "photocard & merch kecil", ["photocard", "pc", "keyring idol", "slogan"], "merchandise", "KR_ID",
  (20e3, 150e3), 0.02, "pcs", (1, 20), 2.0, ("kpop",))
I("K010", "lightstick", ["lightstick", "official lightstick", "ls"], "merchandise", "KR_ID", (700e3, 1.1e6),
  0.5, "pcs", (1, 2), 1.4, ("kpop",), battery="alkaline")
I("K011", "boneka & plushie", ["boneka", "plushie", "doll idol"], "merchandise", "KR_ID", (150e3, 600e3),
  0.3, "pcs", (1, 4), 1.2, ("kpop",))

# ---------------------------------------------------------------- KR -> ID: makanan
I("K020", "ramyeon", ["ramen korea", "shin ramyun", "buldak", "samyang", "mie korea"], "makanan_minuman",
  "KR_ID", (15e3, 30e3), 0.14, "bks", (3, 20), 3.5, food=True, meat_p={"none": 0.55, "beef": 0.35, "pork": 0.10})
I("K021", "gochujang & doenjang", ["gochujang", "doenjang", "saus korea", "ssamjang"], "makanan_minuman",
  "KR_ID", (60e3, 160e3), 0.5, "pcs", (1, 4), 1.8, food=True)
I("K022", "kimchi kemasan", ["kimchi", "kimchi kaleng", "kimchi pouch"], "makanan_minuman", "KR_ID",
  (50e3, 140e3), 0.5, "pack", (1, 4), 1.3, food=True, fermented_fresh=True, homemade_p=0.25)
I("K023", "rumput laut gim", ["gim", "seaweed snack", "nori korea", "rumput laut"], "makanan_minuman",
  "KR_ID", (20e3, 80e3), 0.05, "pack", (2, 15), 2.0, food=True, seafood=True)
I("K024", "snack korea", ["honey butter chip", "snack korea", "pepero", "choco pie korea"],
  "makanan_minuman", "KR_ID", (20e3, 60e3), 0.15, "pack", (2, 15), 2.5, food=True)
I("K025", "tteokbokki instan", ["tteokbokki", "topokki instan", "rice cake"], "makanan_minuman", "KR_ID",
  (40e3, 90e3), 0.4, "pack", (1, 6), 1.2, food=True, meat_p={"none": 0.8, "beef": 0.1, "pork": 0.1})
I("K026", "dendeng sapi korea", ["beef jerky", "jerky korea", "육포"], "makanan_minuman", "KR_ID",
  (180e3, 450e3), 0.2, "pack", (1, 3), 0.35, food=True, meat="beef", meat_product=True)
I("K027", "daging bulgogi beku", ["bulgogi", "daging sapi korea", "samgyeopsal beku", "daging hanwoo"],
  "makanan_minuman", "KR_ID", (300e3, 900e3), 1.0, "pack", (1, 3), 0.15, food=True,
  meat_p={"beef": 0.6, "pork": 0.4}, fresh_meat=True)
I("K028", "kopi sachet korea", ["maxim mocha", "kopi korea", "kopi mix korea"], "makanan_minuman", "KR_ID",
  (90e3, 200e3), 1.2, "box", (1, 3), 1.0, food=True)
I("K029", "ginseng merah ekstrak", ["red ginseng", "ginseng merah", "korean red ginseng", "hongsam"],
  "suplemen_obat", "KR_ID", (400e3, 2.5e6), 0.3, "box", (1, 8), 1.6, supplement=True, banned_p=0.0)
I("K030", "akar ginseng segar", ["ginseng segar", "akar ginseng", "susam"], "tanaman_hewan", "KR_ID",
  (300e3, 1.2e6), 0.5, "pack", (1, 3), 0.25, fresh_produce=True)
I("K031", "suplemen korea", ["kolagen", "vitamin c korea", "suplemen diet", "probiotik korea"],
  "suplemen_obat", "KR_ID", (150e3, 600e3), 0.2, "box", (1, 8), 1.6, supplement=True, banned_p=0.03)
I("K032", "obat korea", ["obat flu korea", "salep korea", "obat bebas korea"], "suplemen_obat", "KR_ID",
  (40e3, 150e3), 0.05, "pcs", (1, 6), 0.7, medicine=True)
I("K033", "soju", ["soju", "chamisul", "soju buah"], "alkohol_tembakau", "KR_ID", (40e3, 80e3), 0.4, "btl",
  (1, 6), 1.2, alcohol_pct=16.5, liquid_ml=360)
I("K034", "makgeolli", ["makgeolli", "arak beras korea"], "alkohol_tembakau", "KR_ID", (30e3, 70e3), 0.8,
  "btl", (1, 4), 0.4, alcohol_pct=6.0, liquid_ml=750)
I("K035", "rokok korea", ["esse", "rokok korea", "rokok slim"], "alkohol_tembakau", "KR_ID", (45e3, 70e3),
  0.03, "bks", (1, 10), 0.4, tobacco=True)

# ---------------------------------------------------------------- KR -> ID: fashion & elektronik
I("K040", "pakaian baru korea", ["hoodie", "coat korea", "dress korea", "baju korea"], "fashion", "KR_ID",
  (150e3, 900e3), 0.5, "pcs", (1, 6), 2.5)
I("K041", "pakaian bekas", ["baju bekas", "thrift korea", "preloved bal", "pakaian second"], "fashion",
  "KR_ID", (20e3, 80e3), 0.4, "pcs", (5, 40), 0.35, used=True)
I("K042", "sepatu", ["sneakers", "sepatu korea", "running shoes"], "fashion", "BOTH", (500e3, 3e6), 1.0,
  "psg", (1, 3), 1.5, brand="luxury")
I("K043", "tas branded", ["tas", "handbag", "tas mewah", "tas brand"], "fashion", "BOTH", (1.5e6, 45e6),
  0.8, "pcs", (1, 2), 1.0, brand="luxury")
I("K044", "jam tangan", ["jam", "smartwatch analog", "jam brand"], "fashion", "BOTH", (500e3, 20e6), 0.2,
  "pcs", (1, 2), 0.6, brand="luxury")
I("K045", "handphone", ["hp", "iphone", "galaxy", "smartphone"], "elektronik", "BOTH", (3e6, 25e6), 0.4,
  "unit", (1, 2), 1.2, battery="installed", battery_wh=(12, 20), phone=True)
I("K046", "tablet", ["ipad", "galaxy tab", "tab"], "elektronik", "KR_ID", (4e6, 20e6), 0.6, "unit", (1, 2),
  0.4, battery="installed", battery_wh=(25, 45), phone=True)
I("K047", "laptop", ["notebook", "macbook", "laptop gaming"], "elektronik", "BOTH", (8e6, 35e6), 2.0, "unit",
  (1, 1), 0.4, battery="installed", battery_wh=(45, 99))
I("K048", "earbuds", ["tws", "airpods", "galaxy buds", "headset bluetooth"], "elektronik", "BOTH",
  (500e3, 4e6), 0.1, "unit", (1, 3), 1.2, battery="installed", battery_wh=(0.5, 2))
I("K049", "powerbank", ["power bank", "pb", "baterai cadangan", "charger portable"], "elektronik", "BOTH",
  (150e3, 800e3), 0.3, "unit", (1, 3), 1.0, battery="standalone", battery_wh=(37, 100))
I("K050", "kamera + baterai cadangan", ["kamera", "kamera mirrorless", "action cam"], "elektronik", "BOTH",
  (3e6, 20e6), 0.8, "unit", (1, 1), 0.35, battery="packed_with", battery_wh=(7, 16))
I("K051", "hair dryer & catokan", ["catokan", "hair dryer", "curling iron"], "elektronik", "KR_ID",
  (250e3, 2e6), 0.7, "unit", (1, 2), 0.9)
I("K052", "rice cooker korea", ["cuckoo", "rice cooker", "penanak nasi"], "peralatan_rumah", "KR_ID",
  (1.5e6, 6e6), 5.0, "unit", (1, 1), 0.35)
I("K053", "walkie talkie", ["ht", "handy talky", "radio komunikasi"], "elektronik", "BOTH", (300e3, 2e6),
  0.4, "unit", (1, 4), 0.2, battery="installed", battery_wh=(5, 12), radio=True)
I("K054", "vape", ["vape", "pod", "liquid vape", "rokok elektrik"], "alkohol_tembakau", "BOTH",
  (150e3, 700e3), 0.2, "unit", (1, 4), 0.6, vape=True, battery="installed", battery_wh=(3, 10))
I("K055", "airsoft gun", ["airsoft", "pistol mainan", "replika senjata"], "senjata_tajam", "KR_ID",
  (800e3, 4e6), 1.5, "unit", (1, 1), 0.08, weapon="replica_gun")
I("K056", "manhwa & buku korea", ["manhwa", "buku korea", "komik korea", "buku belajar hangul"], "lainnya",
  "KR_ID", (80e3, 250e3), 0.4, "pcs", (1, 6), 1.3)
I("K057", "emas & uang tunai", ["uang tunai", "emas batangan", "logam mulia", "cash won"],
  "barang_berharga", "BOTH", (2e6, 30e6), 0.05, "pcs", (1, 2), 0.06, cash_gold=True)
I("K058", "spiritus & thinner", ["thinner", "spiritus", "alkohol 96%", "bensin korek"],
  "bahan_kimia_aerosol", "BOTH", (15e3, 60e3), 0.5, "btl", (1, 3), 0.1, alcohol_pct=96, liquid_ml=500)
I("K059", "hand sanitizer", ["sanitizer", "gel antiseptik", "alkohol swab"], "kosmetik_perawatan", "BOTH",
  (15e3, 50e3), 0.15, "btl", (1, 6), 0.6, alcohol_pct=70, liquid_ml=100)
