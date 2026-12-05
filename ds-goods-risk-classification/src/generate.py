"""Generator dataset sintetis barang kiriman Go Saudagar (Indonesia <-> Korea).

Satu baris = satu item barang dalam satu order (setara output ekstraksi Gen AI
dari chat WhatsApp). Label risiko dihitung oleh rule engine (rules.py) dari
atribut ground-truth; kolom fitur yang "terlihat" sengaja diberi noise/missing
agar menyerupai hasil ekstraksi nyata.

Jalankan: python3 src/generate.py  -> data/go_saudagar_barang_sintetis.csv
"""
import os, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from catalog import ITEMS
from rules import label_item, RULE_REF

SEED = 2026
rng = np.random.default_rng(SEED)

USD_IDR, USD_KRW = 16_500, 1_400          # asumsi kurs
ONGKIR_PER_KG = {"kurir_ekspres": 185_000, "pos_ems": 125_000, "kargo_konsolidasi": 80_000}
START, END = pd.Timestamp("2025-01-01"), pd.Timestamp("2026-11-30")
LEBARAN = [pd.Timestamp("2025-03-31"), pd.Timestamp("2026-03-20")]
KOTA_KR = {"Ansan": .22, "Gimhae": .14, "Seoul": .12, "Busan": .10, "Incheon": .08, "Changwon": .07,
           "Hwaseong": .07, "Cheonan": .06, "Daegu": .05, "Gwangju": .04, "Pyeongtaek": .05}
KOTA_ID = {"Jakarta": .20, "Surabaya": .10, "Bandung": .09, "Semarang": .07, "Indramayu": .07,
           "Cirebon": .06, "Malang": .06, "Kendal": .05, "Lampung": .05, "Medan": .06, "Tegal": .05,
           "Yogyakarta": .07, "Makassar": .07}
SEG_KR = {"pekerja_migran": .60, "pelajar": .15, "keluarga_diaspora": .12, "reseller": .13}
SEG_ID = {"pembeli_personal": .58, "penggemar_kpop": .20, "reseller": .22}


def pick(d, size=None):
    k = list(d); p = np.array(list(d.values()), float); p /= p.sum()
    return rng.choice(k, size=size, p=p)


# ------------------------------------------------------------------ pelanggan
def make_customers():
    rows = []
    for i in range(950):
        rows.append(dict(customer_id=f"CKR{i:04d}", pool="KR", segmen=pick(SEG_KR),
                         kota_korea=pick(KOTA_KR), kota_indonesia=pick(KOTA_ID)))
    for i in range(750):
        rows.append(dict(customer_id=f"CID{i:04d}", pool="ID", segmen=pick(SEG_ID),
                         kota_korea=pick(KOTA_KR), kota_indonesia=pick(KOTA_ID)))
    c = pd.DataFrame(rows)
    act = rng.lognormal(0, 0.9, len(c))
    c.loc[c.segmen == "reseller", "act"] = 0
    c["act"] = act * np.where(c.segmen == "reseller", 3.0, 1.0)
    return c


# ------------------------------------------------------------------ musiman
def in_window(d, centers, before, after):
    return any(-before <= (d - c).days <= after for c in centers)


def season(d, arah):
    m = 1.0
    if arah == "ID_KR":
        if in_window(d, LEBARAN, 35, 3):
            m *= 2.1
        if d.month == 12:
            m *= 1.15
    else:
        if (d.month, d.day) in [(11, x) for x in range(8, 15)] + [(12, x) for x in range(9, 16)]:
            m *= 2.2
        if d.month in (3, 6, 9, 12) and d.day <= 7:   # periode sale beauty Korea
            m *= 1.6
        if in_window(d, LEBARAN, 25, 0):
            m *= 1.3
    return m


def tag_mult(item, d, seg):
    m = 1.0
    if "lebaran" in item["tags"] and in_window(d, LEBARAN, 35, 3):
        m *= 3.0
    if "beauty_sale" in item["tags"] and d.month in (3, 6, 9, 12) and d.day <= 7:
        m *= 2.0
    k = item["kategori"]
    seg_m = {
        "pekerja_migran": {"makanan_minuman": 1.6, "alkohol_tembakau": 2.0, "suplemen_obat": 1.3},
        "pelajar": {"makanan_minuman": 1.3, "lainnya": 2.0},
        "keluarga_diaspora": {"fashion": 1.5, "lainnya": 1.5, "makanan_minuman": 1.2},
        "reseller": {"kosmetik_perawatan": 2.2, "fashion": 1.6, "suplemen_obat": 1.8, "makanan_minuman": 1.2},
        "penggemar_kpop": {"merchandise": 6.0, "kosmetik_perawatan": 1.5},
        "pembeli_personal": {"kosmetik_perawatan": 1.5, "elektronik": 1.3},
    }.get(seg, {})
    return m * seg_m.get(k, 1.0)


# ------------------------------------------------------------------ teks
GREET = ["kak", "min", "halo kak", "permisi min", "assalamualaikum kak", "kak mau tanya", "pagi min", ""]
VERB = ["mau titip", "mau kirim", "titip", "jastip", "pesen", "tolong kirimin", "order", "mau nitip"]
TAIL = ["ya kak", "buat keluarga", "buat temen2 kerja", "buat dijual lagi", "bisa ga kak?", "makasih",
        "ke {kota} ya", "kirim minggu ini", "", "", "aman kan kak?"]


def typo(s, p=0.08):
    if rng.random() > p or len(s) < 5:
        return s
    i = rng.integers(1, len(s) - 1)
    op = rng.integers(3)
    if op == 0:
        return s[:i] + s[i + 1:]
    if op == 1:
        return s[:i] + s[i] + s[i:]
    return s[:i] + s[i + 1] + s[i] + s[i + 2:] if i + 2 <= len(s) else s


# ------------------------------------------------------------------ generasi
def generate():
    cust = make_customers()
    items_by_dir = {a: [it for it in ITEMS if it["arah"] in (a, "BOTH")] for a in ("ID_KR", "KR_ID")}
    rows, order_no = [], 0
    days = pd.date_range(START, END, freq="D")
    base = {"ID_KR": 4.4, "KR_ID": 2.9}
    for d in days:
        month_idx = (d.year - 2025) * 12 + d.month - 1
        trend = 1 + 0.028 * month_idx
        wk = 1.15 if d.dayofweek >= 5 else 0.94       # pekerja migran pesan di akhir pekan
        for arah in ("ID_KR", "KR_ID"):
            n = rng.poisson(base[arah] * trend * season(d, arah) * (wk if arah == "ID_KR" else 1))
            pool = cust[cust.pool == ("KR" if arah == "ID_KR" else "ID")]
            p = pool.act.values / pool.act.sum()
            for _ in range(n):
                order_no += 1
                c = pool.iloc[rng.choice(len(pool), p=p)]
                rows.extend(make_order(order_no, d, arah, c, items_by_dir[arah]))
    return pd.DataFrame(rows)


def make_order(order_no, d, arah, c, items):
    seg = c.segmen
    if arah == "ID_KR":
        ch = pick({"kargo_konsolidasi": .5, "kurir_ekspres": .25, "pos_ems": .25})
    else:
        ch = pick({"kurir_ekspres": .4, "pos_ems": .3, "kargo_konsolidasi": .3})
    if seg == "reseller" and rng.random() < .5:
        ch = "kargo_konsolidasi"
    n_items = 1 + rng.poisson(1.5 + (1.0 if seg == "reseller" else 0))
    w = np.array([it["w"] * tag_mult(it, d, seg) for it in items])
    idx = rng.choice(len(items), size=min(n_items, len(items)), replace=False, p=w / w.sum())

    lines = []
    for j in idx:
        it = items[j]
        f = dict(it["flags"])
        lo, hi = it["qty"]
        qty = int(rng.integers(lo, hi + 1))
        if seg == "reseller" and rng.random() < .5:
            qty *= int(rng.integers(2, 6))
        elif rng.random() < .05:
            qty *= int(rng.integers(2, 4))
        # sampel atribut tersembunyi
        if "meat_p" in f:
            f["meat"] = pick(f.pop("meat_p"))
        bp = f.pop("banned_p", 0) * (1.6 if seg == "reseller" else 1)
        f["banned"] = bool(rng.random() < bp)
        f["homemade"] = bool(rng.random() < f.pop("homemade_p", 0))
        wh = f.pop("battery_wh", None)
        f["battery_wh_true"] = float(np.round(rng.uniform(*wh), 1)) if wh else 0.0
        if wh and it["code"] == "K049" and rng.random() < .12:
            f["battery_wh_true"] = float(np.round(rng.uniform(101, 160), 1))   # power bank jumbo
        ref = float(np.sqrt(it["price"][0] * it["price"][1]))
        unit = float(np.exp(rng.uniform(np.log(it["price"][0]), np.log(it["price"][1]))))
        brand = f.get("brand")
        cp = {"luxury": .10, "premium": .04}.get(brand, 0) * (2 if seg == "reseller" else 1)
        f["counterfeit"] = bool(rng.random() < cp)
        if f["counterfeit"]:
            unit = ref * rng.uniform(.08, .35)
        elif brand and rng.random() < .05:
            unit = ref * rng.uniform(.28, .55)                         # outlet / preloved / diskon besar
        unit = float(np.round(unit, -2))
        nilai_idr = unit * qty
        berat = it["wt"] * qty * rng.uniform(.9, 1.15)
        lines.append(dict(it=it, f=f, qty=qty, unit=unit, ref=ref, nilai_idr=nilai_idr, berat=berat))

    order_cos = sum(l["qty"] for l in lines if l["f"].get("cosmetic"))
    order_food = sum(l["berat"] for l in lines if l["f"].get("food"))
    order_usd = sum(l["nilai_idr"] for l in lines) / USD_IDR

    out = []
    for k, l in enumerate(lines, 1):
        it, f = l["it"], l["f"]
        ctx = dict(arah=arah, channel=ch, qty=l["qty"], nilai_usd=l["nilai_idr"] / USD_IDR,
                   order_cosmetic_pcs=order_cos, order_food_kg=order_food)
        label, reasons = label_item(it, f, ctx)
        out.append(row_features(order_no, k, d, arah, ch, c, it, f, l, label, reasons,
                                order_cos, order_food, order_usd, len(lines)))
    return out


def observe_cat(true, choices, p_unknown, p_wrong=0.0):
    r = rng.random()
    if r < p_unknown:
        return "tidak_diketahui"
    if r < p_unknown + p_wrong:
        return rng.choice([c for c in choices if c != true])
    return true


def row_features(order_no, k, d, arah, ch, c, it, f, l, label, reasons, order_cos, order_food,
                 order_usd, n_lines):
    alias = rng.choice(it["aliases"] + [it["nama"]])
    nama = typo(str(alias))
    cats = ["makanan_minuman", "kosmetik_perawatan", "suplemen_obat", "fashion", "elektronik",
            "merchandise", "kerajinan_budaya", "alkohol_tembakau", "peralatan_rumah",
            "bahan_kimia_aerosol", "tanaman_hewan", "barang_berharga", "senjata_tajam", "lainnya"]
    kat = it["kategori"] if rng.random() > .05 else rng.choice(cats)

    b = f.get("battery", "none")
    bat_map = {"none": "tidak", "installed": "ya_terpasang", "standalone": "ya_lepas",
               "packed_with": "ya_disertakan", "alkaline": "ya_alkaline"}
    baterai = observe_cat(bat_map[b], list(bat_map.values()), .12, .03)
    wh = f["battery_wh_true"] if (b != "none" and b != "alkaline" and rng.random() > .45) else np.nan

    if f.get("aerosol"):
        bentuk = "aerosol"
    elif f.get("liquid_ml") or f.get("alcohol_pct"):
        bentuk = "cair"
    elif it["code"] in ("H001", "H008", "F017", "F018", "K028", "H002"):
        bentuk = "bubuk"
    else:
        bentuk = "padat"
    vol = f.get("liquid_ml", 0)
    vol = float(vol * l["qty"]) if vol and rng.random() > .25 else (0.0 if not vol else np.nan)
    alc = f.get("alcohol_pct", 0)
    alc_obs = float(alc) if (alc == 0 or rng.random() > .3) else np.nan

    meat_true = {"none": "tidak", "beef": "ya_sapi", "pork": "ya_babi", "chicken": "ya_ayam"}[f.get("meat", "none")]
    daging = observe_cat(meat_true, ["tidak", "ya_sapi", "ya_babi", "ya_ayam"], .15, .05) if f.get("food") else "tidak"

    if f.get("food") or f.get("cosmetic") or f.get("jamu"):
        kemasan = observe_cat("rumahan" if f["homemade"] else "pabrikan_berlabel",
                              ["rumahan", "pabrikan_berlabel"], .2, .04)
    else:
        kemasan = "pabrikan_berlabel"
    regulated = f.get("cosmetic") or f.get("supplement") or f.get("jamu") or f.get("medicine")
    if regulated:
        if f["banned"]:
            izin = "tidak" if rng.random() < .8 else "tidak_diketahui"
        else:
            izin = pick({"ya": .55, "tidak": .15, "tidak_diketahui": .30})
    else:
        izin = "tidak_relevan"

    nilai_usd_line = l["nilai_idr"] / USD_IDR
    ongkir = l["berat"] * ONGKIR_PER_KG[ch]
    status, rugi = outcome(label, l["nilai_idr"], ongkir)
    if arah == "ID_KR":
        de_min = order_usd > 150
        bea = l["nilai_idr"] * (0.08 + 0.10 * 1.08) if de_min else 0.0
    else:
        de_min = order_usd > 3
        rate = {"kosmetik_perawatan": .15, "fashion": .25, "lainnya": 0.0}.get(it["kategori"], .075)
        if it["code"] in ("K056",):
            rate = 0.0
        bea = l["nilai_idr"] * (rate + 0.11 * (1 + rate)) if de_min else 0.0

    kota = c.kota_korea if arah == "ID_KR" else c.kota_indonesia
    chat = " ".join(x for x in [rng.choice(GREET), rng.choice(VERB), nama, f"{l['qty']} {it['unit']}",
                                rng.choice(TAIL).format(kota=kota)] if x).strip()
    return dict(
        order_id=f"GS-{d:%y%m}-{order_no:05d}", item_line=k, tanggal_order=d.date().isoformat(),
        customer_id=c.customer_id, segmen_pelanggan=c.segmen, arah_pengiriman=arah, channel=ch,
        kota_asal=(c.kota_indonesia if arah == "ID_KR" else c.kota_korea),
        kota_tujuan=(c.kota_korea if arah == "ID_KR" else c.kota_indonesia),
        deskripsi_chat=chat, nama_barang=nama, kategori=kat, jumlah=l["qty"], satuan=it["unit"],
        harga_satuan_idr=l["unit"], nilai_total_idr=round(l["nilai_idr"]),
        nilai_total_usd=round(nilai_usd_line, 2), nilai_total_krw=round(nilai_usd_line * USD_KRW, -2),
        berat_kg=round(l["berat"], 2), bentuk_barang=bentuk, volume_total_ml=vol,
        kadar_alkohol_pct=alc_obs, mengandung_baterai=baterai, kapasitas_baterai_wh=wh,
        mengandung_daging=daging, jenis_kemasan=kemasan, izin_edar=izin,
        tier_merek=f.get("brand", "non_brand"),
        rasio_harga_vs_referensi=round(l["unit"] / l["ref"], 3),
        jumlah_item_order=n_lines, total_pcs_kosmetik_order=order_cos,
        total_berat_pangan_order_kg=round(order_food, 2), nilai_order_usd=round(order_usd, 2),
        melewati_de_minimis=bool(de_min), estimasi_bea_pajak_idr=round(bea, -2),
        estimasi_ongkir_idr=round(ongkir, -2),
        # ---- target & kolom pasca-kejadian (JANGAN dipakai sebagai fitur model)
        label_risiko=label, alasan_risiko=";".join(reasons),
        dasar_regulasi=" | ".join(RULE_REF[r] for r in reasons[:2]),
        status_pengiriman=status, kerugian_idr=round(rugi, -2), kode_katalog=it["code"],
    )


def outcome(label, nilai, ongkir):
    probs = {"ALLOWED": {"lolos": .965, "ditahan_pemeriksaan": .03, "dikembalikan": .005},
             "RESTRICTED": {"lolos": .50, "ditahan_pemeriksaan": .30, "dikembalikan": .13, "dimusnahkan": .07},
             "PROHIBITED": {"lolos": .12, "dikembalikan": .33, "dimusnahkan": .55}}[label]
    s = pick(probs)
    rugi = {"lolos": 0, "ditahan_pemeriksaan": 100_000 + .10 * nilai,
            "dikembalikan": 2 * ongkir + 150_000, "dimusnahkan": nilai + ongkir}[s]
    return s, rugi


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    os.makedirs(out_dir, exist_ok=True)
    df = generate()
    path = os.path.join(out_dir, "go_saudagar_barang_sintetis.csv")
    df.to_csv(path, index=False)
    print(df.shape, df.order_id.nunique(), "orders")
    print(df.label_risiko.value_counts(normalize=True).round(3))
    print(pd.crosstab(df.arah_pengiriman, df.label_risiko, normalize="index").round(3))
