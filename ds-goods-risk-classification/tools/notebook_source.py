# %% [markdown]
# # Go Saudagar — EDA & Sistem Prediksi Risiko Barang Kiriman (Indonesia ⇄ Korea)
#
# **Tim A26-CS043 · Data Science Specialist** — Capstone Asah 2026
#
# Notebook ini menjawab kebutuhan *Data Science & Machine Learning* di Project Plan:
# 1. Dataset komoditas kiriman + aturan barang terlarang/dibatasi (dibangun **sintetis** berbasis riset regulasi karena tidak ada data publik yang mewakili).
# 2. **EDA mendalam** untuk menemukan *business insight* yang dapat ditindaklanjuti.
# 3. **Sistem prediksi risiko** 3 kelas: `ALLOWED` / `RESTRICTED` / `PROHIBITED` dengan perbandingan ≥ 2 model dan metrik F1/Precision.
#
# > ⚠️ **Penting — data sintetis.** Setiap baris dibuat oleh `src/generate.py` dari katalog 100+ barang jastip (`src/catalog.py`) dan diberi label oleh rule engine (`src/rules.py`) yang diturunkan dari laporan *Regulasi barang kiriman Indonesia Korea* (KCS/MFDS/APQA/Korea Post, PMK 96/2023 jo. 4/2025, Permendag, BPOM, IATA DGR 2026, Permendag 6/2026). Pola musiman, segmen, harga, dan status bea cukai adalah **asumsi terkontrol**. Insight di sini menunjukkan *apa yang harus dicari* pada data nyata Go Saudagar, bukan fakta pasar. Ganti CSV dengan data riil setelah sistem berjalan, lalu jalankan ulang notebook ini.

# %% [markdown]
# ## 1. Setup

# %%
import warnings, json, re
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import matplotlib.pyplot as plt, matplotlib.ticker as mtick
import seaborn as sns

pd.set_option("display.max_columns", 50); pd.set_option("display.width", 160)
LABELS = ["ALLOWED", "RESTRICTED", "PROHIBITED"]
LCOL = {"ALLOWED": "#0aac23", "RESTRICTED": "#fbb315", "PROHIBITED": "#dc3c3d"}   # status palette
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
plt.rcParams.update({"figure.dpi": 100, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#999999", "axes.labelcolor": "#191919", "xtick.color": "#666666",
                     "ytick.color": "#666666", "axes.grid": True, "grid.color": "#ececec", "grid.linewidth": .8,
                     "axes.axisbelow": True, "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 11})
rp = lambda x: f"Rp{x/1e6:,.1f} jt"

df = pd.read_csv("data/go_saudagar_barang_sintetis.csv", parse_dates=["tanggal_order"])
print(df.shape, "| order unik:", df.order_id.nunique(), "| pelanggan unik:", df.customer_id.nunique())
print("Periode:", df.tanggal_order.min().date(), "→", df.tanggal_order.max().date())
df.head(3)

# %% [markdown]
# ## 2. Data understanding & kualitas data
# Kolom dibagi tiga kelompok (detail di `data/data_dictionary.md`):
# - **Fitur saat intake** — tersedia ketika Gen AI mengekstrak chat WhatsApp (nama barang, kategori, jumlah, nilai, berat, baterai, daging, kemasan, izin edar, dst.). Beberapa sengaja *noisy*/kosong (`tidak_diketahui`, NaN) seperti hasil ekstraksi nyata.
# - **Target** — `label_risiko`, plus penjelasan `alasan_risiko` & `dasar_regulasi`.
# - **Pasca-kejadian** — `status_pengiriman`, `kerugian_idr`, `kode_katalog`: hanya untuk analisis bisnis, **dilarang** dipakai sebagai fitur (leakage).

# %%
info = pd.DataFrame({"dtype": df.dtypes.astype(str), "missing_%": (df.isna().mean()*100).round(1),
                     "n_unique": df.nunique()})
unknown = {c: (df[c] == "tidak_diketahui").mean()*100 for c in df.columns if df[c].dtype == object}
info["tidak_diketahui_%"] = pd.Series(unknown).round(1)
print("Duplikat baris:", df.duplicated().sum(), "| duplikat (order_id,item_line):",
      df.duplicated(["order_id", "item_line"]).sum())
info

# %%
num = ["jumlah", "harga_satuan_idr", "nilai_total_usd", "berat_kg", "rasio_harga_vs_referensi",
       "nilai_order_usd", "estimasi_ongkir_idr", "kerugian_idr"]
df[num].describe(percentiles=[.5, .9, .99]).T.round(2)

# %% [markdown]
# **Catatan kualitas data**
# - `kapasitas_baterai_wh` kosong ±97% — wajar, hanya relevan untuk barang berbaterai, dan ~45% barang berbaterai pun tidak menyebut Wh. `alasan_risiko` kosong = barang ALLOWED.
# - Kolom kategorikal memakai nilai eksplisit `tidak_diketahui` (bukan NaN) agar model bisa belajar bahwa "informasi tidak lengkap" itu sendiri sinyal risiko.
# - Distribusi nilai & jumlah sangat *right-skewed* (p99 jauh di atas median) → gunakan skala log saat visualisasi & model berbasis pohon/robust.

# %% [markdown]
# ## 3. Pertanyaan bisnis
# | # | Pertanyaan | Keputusan yang dibantu |
# |---|---|---|
# | Q1 | Berapa porsi barang berisiko, dan bedanya per arah pengiriman? | Prioritas pengecekan admin |
# | Q2 | Barang & aturan apa yang paling sering memicu RESTRICTED/PROHIBITED (Pareto)? | Materi edukasi pelanggan & FAQ chatbot |
# | Q3 | Berapa kerugian finansial akibat barang ditahan/dikembalikan/dimusnahkan, dan dari mana asalnya? | Kebijakan penolakan di awal |
# | Q4 | Apakah channel (kurir/EMS/kargo) mengubah risiko barang DG? | Routing channel otomatis |
# | Q5 | Segmen pelanggan mana yang paling berisiko? Seberapa terkonsentrasi? | Verifikasi tambahan per pelanggan |
# | Q6 | Bagaimana pola musiman (Lebaran, 11.11/12.12, sale beauty) memengaruhi volume & risiko? | Kapasitas admin & kampanye edukasi |
# | Q7 | Berapa order yang melewati ambang de minimis (USD 150 Korea / USD 3 Indonesia)? | Transparansi biaya ke pelanggan |
# | Q8 | Apakah harga tidak wajar bisa menjadi sinyal barang palsu? | Fitur model & red-flag admin |

# %% [markdown]
# ### Q1 — Distribusi label risiko per arah

# %%
ct = pd.crosstab(df.arah_pengiriman, df.label_risiko, normalize="index")[LABELS]
cnt = pd.crosstab(df.arah_pengiriman, df.label_risiko)[LABELS]
fig, ax = plt.subplots(figsize=(8, 2.6))
left = np.zeros(len(ct))
for lab in LABELS:
    ax.barh(ct.index, ct[lab], left=left, color=LCOL[lab], label=lab, edgecolor="white", linewidth=2)
    for i, v in enumerate(ct[lab]):
        ax.text(left[i] + v/2, i, f"{v:.0%}", ha="center", va="center",
                color="#0b0b0b" if lab == "RESTRICTED" else "white", fontsize=9)
    left += ct[lab].values
ax.xaxis.set_major_formatter(mtick.PercentFormatter(1)); ax.set_xlim(0, 1); ax.grid(False)
ax.set_title("Komposisi label risiko per arah pengiriman (baris barang)")
ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, -.18), frameon=False)
plt.show()
order_any = df.groupby(["order_id", "arah_pengiriman"]).label_risiko.agg(
    lambda s: "PROHIBITED" if (s == "PROHIBITED").any() else ("RESTRICTED" if (s == "RESTRICTED").any() else "ALLOWED"))
print("Jumlah baris:\n", cnt, "\n")
print("Level ORDER — % order yang memuat ≥1 barang berisiko:")
print(pd.crosstab(order_any.index.get_level_values(1), order_any, normalize="index")[LABELS].round(3))

# %% [markdown]
# ### Q2 — Pareto pemicu risiko: barang & aturan

# %%
risky = df[df.label_risiko != "ALLOWED"].copy()
reasons = risky.assign(rule=risky.alasan_risiko.str.split(";")).explode("rule")
top_rule = (reasons.groupby(["rule", "arah_pengiriman"]).size().unstack(fill_value=0)
            .assign(total=lambda d: d.sum(1)).sort_values("total", ascending=False).head(15))
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
t = top_rule.iloc[::-1]
ax[0].barh(t.index, t["ID_KR"], color=SERIES[0], label="ID→KR", edgecolor="white", linewidth=1)
ax[0].barh(t.index, t["KR_ID"], left=t["ID_KR"], color=SERIES[1], label="KR→ID", edgecolor="white", linewidth=1)
ax[0].set_title("15 aturan yang paling sering terpicu"); ax[0].legend(frameon=False, loc="lower right")
ax[0].set_xlabel("jumlah baris barang")
# Pareto per barang (kode katalog → nama kanonik)
canon = df.groupby("kode_katalog").nama_barang.agg(lambda s: s.mode()[0])
from importlib import import_module
import sys; sys.path.insert(0, "src")
cat = {it["code"]: it["nama"] for it in import_module("catalog").ITEMS}
pb = risky.groupby("kode_katalog").size().sort_values(ascending=False)
cum = pb.cumsum() / pb.sum()
top = pb.head(15)
ax[1].bar(range(len(top)), top.values, color=SERIES[0], edgecolor="white", linewidth=2)
ax[1].set_xticks(range(len(top))); ax[1].set_xticklabels([cat[c] for c in top.index], rotation=60, ha="right", fontsize=8)
for i, (v, c_) in enumerate(zip(top.values, cum.head(15).values)):
    ax[1].text(i, v + 5, f"{c_:.0%}", ha="center", fontsize=7, color="#666666")
ax[1].set_title("Pareto barang berisiko (15 teratas; angka = % kumulatif)"); ax[1].set_ylabel("baris berisiko")
plt.tight_layout(); plt.show()
n80 = (cum <= .8).sum() + 1
print(f"{n80} dari {len(pb)} jenis barang menyumbang 80% baris berisiko.")
print(top_rule.head(10))

# %% [markdown]
# ### Q3 — Kerugian finansial (status bea cukai & kerugian)

# %%
loss = df.groupby("label_risiko").agg(baris=("order_id", "size"), kerugian=("kerugian_idr", "sum"),
                                      nilai_barang=("nilai_total_idr", "sum")).loc[LABELS]
loss["kerugian_%"] = loss.kerugian / loss.kerugian.sum() * 100
loss["kerugian_per_baris"] = loss.kerugian / loss.baris
print(loss.assign(kerugian=loss.kerugian.map(rp), nilai_barang=loss.nilai_barang.map(rp),
                  kerugian_per_baris=loss.kerugian_per_baris.map(lambda x: f"Rp{x:,.0f}")).round(1))
st = pd.crosstab(df.label_risiko, df.status_pengiriman, normalize="index").loc[LABELS].round(3)
print("\nStatus pengiriman per label:\n", st)
months = df.tanggal_order.dt.to_period("M").nunique()
print(f"\nTotal kerugian {rp(df.kerugian_idr.sum())} selama {months} bulan ≈ {rp(df.kerugian_idr.sum()/months)}/bulan")

top_loss = (df.groupby("kode_katalog").kerugian_idr.sum().sort_values(ascending=False).head(12) / 1e6)
fig, ax = plt.subplots(figsize=(9, 4))
dom = df.groupby("kode_katalog").label_risiko.agg(lambda s: s.mode()[0])
ax.barh([cat[c] for c in top_loss.index[::-1]], top_loss.values[::-1],
        color=[LCOL[dom[c]] for c in top_loss.index[::-1]], edgecolor="white", linewidth=2)
ax.set_xlabel("total kerugian (Rp juta)"); ax.set_title("12 barang penyumbang kerugian terbesar (warna = label dominan)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=LCOL[l], label=l) for l in LABELS], frameon=False, loc="lower right")
plt.show()

# %% [markdown]
# ### Q4 — Pengaruh channel pada barang dangerous goods (DG)

# %%
dg_rules = ["DG_BATT_INSTALLED", "DG_BATT_PACKED", "DG_FLAMMABLE_LIQ", "DG_AEROSOL", "DG_ALCOHOL_MID", "KR_BIRDNEST"]
dg_codes = reasons[reasons.rule.isin(dg_rules)].kode_katalog.unique()
dg = df[df.kode_katalog.isin(dg_codes)]
ch = pd.crosstab(dg.channel, dg.label_risiko, normalize="index").reindex(columns=LABELS, fill_value=0)
fig, ax = plt.subplots(figsize=(8, 2.8))
left = np.zeros(len(ch))
for lab in LABELS:
    ax.barh(ch.index, ch[lab], left=left, color=LCOL[lab], label=lab, edgecolor="white", linewidth=2)
    for i, v in enumerate(ch[lab]):
        if v > .04: ax.text(left[i]+v/2, i, f"{v:.0%}", ha="center", va="center",
                            color="#0b0b0b" if lab == "RESTRICTED" else "white", fontsize=9)
    left += ch[lab].values
ax.set_xlim(0, 1); ax.grid(False); ax.xaxis.set_major_formatter(mtick.PercentFormatter(1))
ax.set_title(f"Barang sensitif DG (parfum, aerosol, gadget berbaterai, dll.; n={len(dg):,}) per channel")
ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, -.2), frameon=False); plt.show()
ems_p = dg[(dg.channel == "pos_ems") & (dg.label_risiko == "PROHIBITED")]
print(f"Baris DG lewat EMS yang jadi PROHIBITED: {len(ems_p):,} | kerugiannya {rp(ems_p.kerugian_idr.sum())}")
print("Barang utama:", ems_p.kode_katalog.map(cat).value_counts().head(6).to_dict())

# %% [markdown]
# ### Q5 — Segmen pelanggan & konsentrasi risiko

# %%
seg = (df.groupby(["arah_pengiriman", "segmen_pelanggan"])
         .agg(baris=("order_id", "size"), order=("order_id", "nunique"),
              pct_restricted=("label_risiko", lambda s: (s == "RESTRICTED").mean()*100),
              pct_prohibited=("label_risiko", lambda s: (s == "PROHIBITED").mean()*100),
              kerugian_per_order=("kerugian_idr", "sum")))
seg["kerugian_per_order"] = (seg.kerugian_per_order / seg.order).round(-3)
print(seg.round(1))
cust = df.groupby("customer_id").agg(prohib=("label_risiko", lambda s: (s == "PROHIBITED").sum()),
                                     rugi=("kerugian_idr", "sum"), seg=("segmen_pelanggan", "first"))
cs = cust.sort_values("rugi", ascending=False)
share10 = cs.rugi.head(int(len(cs)*.1)).sum() / cs.rugi.sum()
rep = (cust.prohib >= 3).sum()
print(f"\n10% pelanggan teratas menyumbang {share10:.0%} total kerugian.")
print(f"{rep} pelanggan ({rep/len(cust):.1%}) mengirim barang PROHIBITED ≥3 kali (repeat offender).")
print("Komposisi segmen repeat offender:", cust[cust.prohib >= 3].seg.value_counts().to_dict())
fig, ax = plt.subplots(figsize=(6, 4))
x = np.linspace(0, 1, len(cs)); y = cs.rugi.cumsum().values / cs.rugi.sum()
ax.plot(x*100, y*100, color=SERIES[0], lw=2); ax.plot([0, 100], [0, 100], color="#bbbbbb", lw=1, ls="--")
ax.set_xlabel("% pelanggan (diurutkan dari kerugian terbesar)"); ax.set_ylabel("% kumulatif kerugian")
ax.set_title("Kurva konsentrasi kerugian per pelanggan"); plt.show()

# %% [markdown]
# ### Q6 — Musiman: volume order & komposisi risiko

# %%
d = df.assign(bulan=df.tanggal_order.dt.to_period("M").dt.to_timestamp())
vol = d.groupby(["bulan", "arah_pengiriman"]).order_id.nunique().unstack()
riskm = d.groupby(["bulan", "arah_pengiriman"]).label_risiko.apply(lambda s: (s != "ALLOWED").mean()*100).unstack()
fig, ax = plt.subplots(2, 1, figsize=(11, 6), sharex=True)
for i, (a, nm) in enumerate([("ID_KR", "ID→KR"), ("KR_ID", "KR→ID")]):
    ax[0].plot(vol.index, vol[a], color=SERIES[i], lw=2, marker="o", ms=4, label=nm)
    ax[1].plot(riskm.index, riskm[a], color=SERIES[i], lw=2, marker="o", ms=4, label=nm)
for l in ["2025-03-31", "2026-03-20"]:
    for a_ in ax: a_.axvline(pd.Timestamp(l), color="#999999", ls=":", lw=1)
ax[0].text(pd.Timestamp("2025-03-31"), vol.values.max()*.97, " Lebaran", color="#666666", fontsize=8)
ax[0].set_title("Order per bulan"); ax[0].legend(frameon=False)
ax[1].set_title("% baris barang berisiko (RESTRICTED+PROHIBITED)"); ax[1].yaxis.set_major_formatter(mtick.PercentFormatter())
plt.tight_layout(); plt.show()
leb = d[(d.arah_pengiriman == "ID_KR")]
win = leb.tanggal_order.apply(lambda t: any(-35 <= (t - pd.Timestamp(x)).days <= 3 for x in ["2025-03-31", "2026-03-20"]))
cmp_ = leb.groupby(win).agg(order_per_hari=("order_id", lambda s: s.nunique()), hari=("tanggal_order", "nunique"),
                            pct_prohib=("label_risiko", lambda s: (s == "PROHIBITED").mean()*100))
cmp_["order_per_hari"] = cmp_.order_per_hari / cmp_.hari
cmp_.index = ["di luar musim Lebaran", "35 hari jelang Lebaran"]
print(cmp_[["order_per_hari", "pct_prohib"]].round(2))
top_leb = leb[win & (leb.label_risiko == "PROHIBITED")].kode_katalog.map(cat).value_counts().head(5)
print("\nBarang PROHIBITED terbanyak jelang Lebaran (ID→KR):\n", top_leb)
dow = df.groupby([df.tanggal_order.dt.dayofweek, "arah_pengiriman"]).order_id.nunique().unstack()
dow.index = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
print("\nOrder per hari dalam minggu:\n", dow)

# %% [markdown]
# ### Q7 — Ambang de minimis & beban bea/pajak

# %%
orders = df.groupby("order_id").agg(arah=("arah_pengiriman", "first"), nilai=("nilai_order_usd", "first"),
                                    bea=("estimasi_bea_pajak_idr", "sum"))
fig, ax = plt.subplots(1, 2, figsize=(12, 3.6))
for i, (a, thr, nm) in enumerate([("ID_KR", 150, "ID→KR (de minimis Korea USD 150)"),
                                  ("KR_ID", 3, "KR→ID (de minimis Indonesia FOB USD 3)")]):
    v = orders[orders.arah == a].nilai
    ax[i].hist(np.log10(v.clip(lower=.5)), bins=40, color=SERIES[i], edgecolor="white")
    ax[i].axvline(np.log10(thr), color="#191919", lw=1.5, ls="--")
    ax[i].set_xticks([0, 1, 2, np.log10(150), 3, 4]); ax[i].set_xticklabels(["1", "10", "100", "150", "1k", "10k"])
    ax[i].set_title(nm); ax[i].set_xlabel("nilai order (USD, skala log)")
    print(f"{nm}: {(v > thr).mean():.1%} order melewati ambang; median USD {v.median():.0f}; "
          f"{((v > thr*0.8) & (v <= thr)).mean():.1%} order berada 80–100% dari ambang")
plt.tight_layout(); plt.show()
ik = orders[(orders.arah == "ID_KR") & (orders.nilai > 150)]
print(f"Rata-rata estimasi bea+PPN Korea untuk order > USD150: Rp{ik.bea.mean():,.0f} per order")

# %% [markdown]
# ### Q8 — Harga tidak wajar sebagai sinyal barang palsu

# %%
br = df[df.tier_merek != "non_brand"].copy()
br["palsu"] = br.alasan_risiko.fillna("").str.contains("COUNTERFEIT")
fig, ax = plt.subplots(figsize=(8, 3.4))
bins = np.linspace(0, 1.6, 40)
ax.hist(br[~br.palsu].rasio_harga_vs_referensi, bins=bins, color=SERIES[0], alpha=.85, label="asli", edgecolor="white")
ax.hist(br[br.palsu].rasio_harga_vs_referensi, bins=bins, color=LCOL["PROHIBITED"], alpha=.85, label="palsu (COUNTERFEIT)", edgecolor="white")
ax.axvline(.35, color="#191919", ls="--", lw=1); ax.text(.36, ax.get_ylim()[1]*.85, "rasio 0,35", fontsize=8, color="#666666")
ax.set_xlabel("harga satuan ÷ harga referensi"); ax.set_title("Barang bermerek: rasio harga vs referensi")
ax.legend(frameon=False); plt.show()
flag = br.rasio_harga_vs_referensi < .35
from sklearn.metrics import precision_score, recall_score
print(f"Red-flag 'rasio < 0,35' → precision {precision_score(br.palsu, flag):.2f}, recall {recall_score(br.palsu, flag):.2f}")
print("Porsi palsu per segmen:", br.groupby("segmen_pelanggan").palsu.mean().round(3).to_dict())

# %% [markdown]
# ### Ringkasan insight & rekomendasi yang dapat ditindaklanjuti
# > Semua angka di bawah berasal dari data sintetis; besarnya mengikuti asumsi generator. Yang bisa dipakai langsung adalah **pola keputusan** dan **metrik yang perlu dipantau** pada data nyata.
#
# | # | Insight (data) | Rekomendasi yang dapat ditindaklanjuti | Pemilik |
# |---|---|---|---|
# | 1 | **Risiko ada di hampir setiap order**: ~80% order ID→KR dan ~70% order KR→ID memuat ≥1 barang RESTRICTED/PROHIBITED; 45% order ID→KR memuat barang PROHIBITED. | Validasi risiko **per barang** di dasbor (bukan per order); barang PROHIBITED otomatis diblokir dari ekspor manifes sampai admin memutuskan. | FE + DS |
# | 2 | **Produk daging = pemicu PROHIBITED #1 ke Korea** (aturan daging sapi/babi: 1.368 baris). Jelang Lebaran order ID→KR naik dari ±5,9 ke ±11 per hari, dan rendang sapi, abon, dendeng, serta mi instan rasa soto ayam/rendang menjadi barang PROHIBITED terbanyak. | Kampanye chatbot "Kirim Lebaran Aman" mulai 5 minggu sebelum Lebaran; saat pelanggan menyebut rendang/abon/dendeng, bot langsung menolak dan menawarkan alternatif (keripik, kopi, bumbu kering, sambal tanpa daging, mi instan tanpa daging = ALLOWED; rendang ayam retort pabrikan dan kerupuk udang = RESTRICTED, perlu pemeriksaan). | AI Eng |
# | 3 | **RESTRICTED menyumbang kerugian setara PROHIBITED** (50% vs 49% dari ±Rp7,2 M; ±Rp313 jt/bulan). Pemicu utama: indikasi komersial (2.041 baris), kosmetik >20 pcs ke Indonesia (1.206), pangan >5 kg. | Bot memberi peringatan batas kuantitas saat order dibuat (6 botol suplemen/obat ke Korea; 20 pcs kosmetik, 5 kg pangan, 5 pcs suplemen ke Indonesia). Order di atas batas diarahkan ke jalur impor komersial berdokumen (izin BPOM/SKI) — **bukan** dipecah ke beberapa paket, karena bea cukai Korea dapat menggabungkan paket dan menagih ulang pajak (kasus Tax Tribunal 2026). | AI Eng + Admin |
# | 4 | **Channel menentukan label**: 396 baris barang DG yang dikirim lewat EMS menjadi PROHIBITED (kerugian ±Rp1,3 M): parfum, minyak kayu putih, earbuds, handphone, deodoran spray, hand sanitizer. Lewat kurir/kargo, barang yang sama umumnya hanya RESTRICTED (packing Limited Quantity / SoC ≤30%). | Aturan routing otomatis di Back-End: barang cair mudah terbakar, aerosol, dan gadget berbaterai **tidak boleh** memakai EMS; arahkan ke kurir/kargo dengan checklist packing DG. Vape & power bank tetap ditolak di semua channel. | BE |
# | 5 | **Reseller adalah segmen paling mahal**: kerugian per order Rp1,6 jt (ID→KR) dan Rp2,0 jt (KR→ID), 3–6× segmen lain; porsi barang palsu 11,5% vs ±5–6%. 10% pelanggan menyumbang 71% kerugian; 399 pelanggan mengirim barang PROHIBITED ≥3 kali. | Tier verifikasi pelanggan: reseller wajib dokumen (invoice, izin edar), watchlist *repeat offender* di dasbor, dan persetujuan manual untuk pelanggan dengan skor risiko historis tinggi. | DS + FE |
# | 6 | **Puncak akhir pekan**: order ID→KR Sabtu–Minggu ±20% lebih tinggi (pekerja migran libur). Order KR→ID naik saat 11.11/12.12 & periode sale beauty. | Jadwal admin & kuota API Gemini disesuaikan dengan puncak akhir pekan dan tanggal kampanye; siapkan template jawaban FAQ regulasi sebelum musim puncak. | Admin + AI Eng |
# | 7 | **Ambang bea**: 18% order ID→KR melewati USD 150 → seluruh nilai kena bea+PPN Korea (estimasi rata-rata ±Rp2,7 jt/order); hampir semua order KR→ID melewati FOB USD 3 → selalu kena bea 7,5–25% + PPN. | Tambahkan kalkulator estimasi bea/pajak di chatbot & dasbor agar pelanggan tahu biaya sebelum barang dikirim (mengurangi barang ditinggal/ditolak di bea cukai). | AI Eng + BE |
# | 8 | **Harga tidak wajar = sinyal palsu**: rasio harga ÷ referensi < 0,35 menangkap semua barang palsu (recall 1,00) dengan precision 0,67. | Tampilkan red-flag "harga di bawah wajar" pada barang bermerek di dasbor; admin minta bukti pembelian sebelum approve. | DS + FE |

# %% [markdown]
# ## 4. Sistem prediksi risiko
# **Desain**
# - **Unit prediksi:** satu baris barang hasil ekstraksi Gen AI (JSON: nama barang, kategori, jumlah, nilai, + atribut). Fitur agregat order (total pcs kosmetik, total berat pangan) dihitung Back-End sebelum memanggil API.
# - **Fitur:** hanya informasi saat intake. Kolom `alasan_risiko`, `dasar_regulasi`, `status_pengiriman`, `kerugian_idr`, `kode_katalog` **dikeluarkan** (leakage).
# - **Split berbasis waktu:** latih Jan 2025–Jun 2026, uji Jul–Nov 2026 — meniru pemakaian nyata (model memprediksi order masa depan).
# - **Model dibandingkan:** baseline mayoritas, Logistic Regression (TF-IDF + one-hot), Random Forest, dan Gradient Boosting (XGBoost jika terpasang; jika tidak, `HistGradientBoostingClassifier` sklearn — algoritme setara keluarga boosting).
# - **Metrik utama:** macro-F1 (kelas tidak seimbang) dan **recall PROHIBITED** (barang terlarang yang lolos = kerugian terbesar), ditambah precision per kelas.

# %%
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import (classification_report, f1_score, confusion_matrix, precision_recall_fscore_support)
try:
    from xgboost import XGBClassifier; HAS_XGB = True
except ImportError:
    HAS_XGB = False
print("XGBoost tersedia:", HAS_XGB)

TEXT = "nama_barang"
CAT = ["arah_pengiriman", "channel", "kategori", "satuan", "bentuk_barang", "mengandung_baterai",
       "mengandung_daging", "jenis_kemasan", "izin_edar", "tier_merek", "segmen_pelanggan"]
NUM = ["jumlah", "harga_satuan_idr", "nilai_total_usd", "berat_kg", "volume_total_ml", "kadar_alkohol_pct",
       "kapasitas_baterai_wh", "rasio_harga_vs_referensi", "jumlah_item_order", "total_pcs_kosmetik_order",
       "total_berat_pangan_order_kg", "nilai_order_usd"]
LEAK = ["label_risiko", "alasan_risiko", "dasar_regulasi", "status_pengiriman", "kerugian_idr", "kode_katalog"]

def add_feats(X):
    X = X.copy()
    X["log_nilai"] = np.log1p(X.nilai_total_usd); X["log_jumlah"] = np.log1p(X.jumlah)
    X["wh_missing"] = X.kapasitas_baterai_wh.isna().astype(int)
    X["wh_gt100"] = (X.kapasitas_baterai_wh > 100).astype(int)
    X["alk_gt70"] = (X.kadar_alkohol_pct > 70).astype(int)
    X["harga_anomali"] = ((X.tier_merek != "non_brand") & (X.rasio_harga_vs_referensi < .35)).astype(int)
    return X
NUM_ALL = NUM + ["log_nilai", "log_jumlah", "wh_missing", "wh_gt100", "alk_gt70", "harga_anomali"]

cut = pd.Timestamp("2026-07-01")
train, test = df[df.tanggal_order < cut], df[df.tanggal_order >= cut]
Xtr, Xte = add_feats(train[[TEXT] + CAT + NUM]), add_feats(test[[TEXT] + CAT + NUM])
ytr, yte = train.label_risiko, test.label_risiko
print(f"train {len(Xtr):,} baris | test {len(Xte):,} baris")
print(pd.concat([ytr.value_counts(normalize=True), yte.value_counts(normalize=True)], axis=1, keys=["train", "test"]).round(3))

# %%
num_pipe = make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler())
ohe = OneHotEncoder(handle_unknown="ignore", min_frequency=5)
tfidf = lambda: TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), min_df=3, sublinear_tf=True)

pre_sparse = ColumnTransformer([("txt", tfidf(), TEXT), ("cat", ohe, CAT), ("num", num_pipe, NUM_ALL)])
pre_dense = ColumnTransformer([("txt", make_pipeline(tfidf(), TruncatedSVD(60, random_state=0)), TEXT),
                               ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=5, sparse_output=False), CAT),
                               ("num", SimpleImputer(strategy="median", add_indicator=True), NUM_ALL)],
                              sparse_threshold=0)
gb = (XGBClassifier(n_estimators=400, max_depth=6, learning_rate=.08, subsample=.9, colsample_bytree=.8)
      if HAS_XGB else HistGradientBoostingClassifier(max_iter=400, learning_rate=.08, max_leaf_nodes=31,
                                                     class_weight="balanced", random_state=0))
models = {
    "Baseline (mayoritas)": Pipeline([("pre", pre_sparse), ("clf", DummyClassifier(strategy="most_frequent"))]),
    "Logistic Regression": Pipeline([("pre", pre_sparse), ("clf", LogisticRegression(C=3, max_iter=3000, class_weight="balanced"))]),
    "Random Forest": Pipeline([("pre", pre_dense), ("clf", RandomForestClassifier(n_estimators=300, min_samples_leaf=2,
                                class_weight="balanced_subsample", n_jobs=-1, random_state=0))]),
    ("XGBoost" if HAS_XGB else "HistGradientBoosting"): Pipeline([("pre", pre_dense), ("clf", gb)]),
}

# %% [markdown]
# ### 4.1 Cross-validation pada data latih (5-fold stratified)

# %%
skf = StratifiedKFold(5, shuffle=True, random_state=42)
cv_rows = []
enc = {l: i for i, l in enumerate(LABELS)}
for name, m in models.items():
    y_ = ytr.map(enc) if (HAS_XGB and name == "XGBoost") else ytr
    r = cross_validate(m, Xtr, y_, cv=skf, scoring=["f1_macro", "accuracy"], n_jobs=1)
    cv_rows.append({"model": name, "cv_f1_macro": r["test_f1_macro"].mean(), "cv_f1_std": r["test_f1_macro"].std(),
                    "cv_accuracy": r["test_accuracy"].mean(), "fit_detik": r["fit_time"].mean()})
cv_df = pd.DataFrame(cv_rows).set_index("model").round(4); cv_df

# %% [markdown]
# ### 4.2 Evaluasi pada data uji (Jul–Nov 2026)

# %%
res, preds, fitted = [], {}, {}
for name, m in models.items():
    xgb_ = HAS_XGB and name == "XGBoost"
    m.fit(Xtr, ytr.map(enc) if xgb_ else ytr)
    p = m.predict(Xte); p = pd.Series(p).map({v: k for k, v in enc.items()}).values if xgb_ else p
    preds[name], fitted[name] = p, m
    pr, rc, f1, _ = precision_recall_fscore_support(yte, p, labels=LABELS, zero_division=0)
    res.append({"model": name, "f1_macro": f1_score(yte, p, average="macro"), "accuracy": (p == yte).mean(),
                **{f"precision_{l[:4]}": pr[i] for i, l in enumerate(LABELS)},
                **{f"recall_{l[:4]}": rc[i] for i, l in enumerate(LABELS)}})
res_df = pd.DataFrame(res).set_index("model").round(3); res_df

# %%
best_name = res_df.drop("Baseline (mayoritas)").f1_macro.idxmax()
print("Model terbaik (macro-F1 uji):", best_name, "\n")
print(classification_report(yte, preds[best_name], labels=LABELS, digits=3))
fig, axs = plt.subplots(1, 3, figsize=(14, 3.8))
for a, name in zip(axs, [n for n in models if n != "Baseline (mayoritas)"]):
    cm = confusion_matrix(yte, preds[name], labels=LABELS, normalize="true")
    sns.heatmap(cm, annot=True, fmt=".2f", cmap=sns.light_palette("#257de0", as_cmap=True), cbar=False,
                xticklabels=[l[:4] for l in LABELS], yticklabels=[l[:4] for l in LABELS], ax=a, linewidths=2, linecolor="white")
    a.set_title(name); a.set_xlabel("prediksi"); a.set_ylabel("aktual")
plt.tight_layout(); plt.show()

# %% [markdown]
# ### 4.3 Sistem hibrida: guardrail aturan + ML + ambang sensitif biaya
# Model ML bisa salah pada kasus yang sangat penting. Dalam produksi, prediksi digabung dengan **guardrail deterministik** — tetapi hanya dari field yang *pasti* (dihitung Back-End atau angka spesifikasi barang: Wh > 100, alkohol > 70%, total pcs kosmetik/berat pangan per order, nilai > ambang). Field kategorikal hasil tebakan LLM (mis. `mengandung_daging`, `mengandung_baterai`) **tidak** dijadikan guardrail: pada uji coba, guardrail `mengandung_baterai = ya_lepas` salah pada 41 dari 80 baris karena noise ekstraksi — biarkan model ML (yang juga membaca nama barang) yang menimbangnya. Label akhir = yang paling berat.
#
# Ambang probabilitas PROHIBITED dipilih dengan **matriks biaya bisnis** (meloloskan barang terlarang = biaya 10, terlarang dianggap RESTRICTED = 3, RESTRICTED dianggap aman = 4, alarm palsu = 1–2) pada data validasi Mei–Jun 2026, bukan pada data uji.

# %%
SEVI = {l: i for i, l in enumerate(LABELS)}
def guardrail(X):
    """Hanya aturan dari field yang PASTI (dihitung Back-End / fisik barang), bukan field hasil tebakan LLM."""
    g = np.zeros(len(X), int)
    def up(mask, lvl): np.maximum.at(g, np.where(mask)[0], lvl)
    a = X.arah_pengiriman.values
    up((X.kapasitas_baterai_wh > 100).values, 2)                             # baterai > 100 Wh
    up((X.kadar_alkohol_pct > 70).values, 2)                                 # alkohol > 70% ABV
    up((a == "KR_ID") & X.kategori.eq("kosmetik_perawatan").values & (X.total_pcs_kosmetik_order > 20).values, 1)
    up((a == "KR_ID") & X.kategori.eq("makanan_minuman").values & (X.total_berat_pangan_order_kg > 5).values, 1)
    up((a == "ID_KR") & (X.nilai_total_usd > 2000).values, 1)
    up((a == "KR_ID") & (X.nilai_total_usd > 1500).values, 1)
    return g

# Matriks biaya bisnis (baris = aktual, kolom = prediksi): meloloskan barang terlarang paling mahal
COST = pd.DataFrame([[0, 1, 2], [4, 0, 1], [10, 3, 0]], index=LABELS, columns=LABELS)
def avg_cost(y, p):
    cm = confusion_matrix(y, p, labels=LABELS)
    return (cm * COST.values).sum() / cm.sum()

best = fitted[best_name]
def proba(model, X):
    P = model.predict_proba(X); cls = list(model.classes_)
    cls = [LABELS[c] if isinstance(c, (int, np.integer)) else c for c in cls]
    return P[:, [cls.index(l) for l in LABELS]]

def hybrid_predict(model, X, t_prohib=None):
    P = proba(model, X)
    ml = P.argmax(1)
    if t_prohib is not None:
        ml = np.where(P[:, 2] >= t_prohib, 2, np.where(ml == 2, 1, ml))
    final = np.maximum(ml, guardrail(X))
    return np.array(LABELS)[final], P

# pilih ambang PROHIBITED via validasi waktu (bulan Mei–Jun 2026 dari data latih)
val_mask = train.tanggal_order >= "2026-05-01"
m_val = __import__("sklearn").base.clone(best)
xgb_ = HAS_XGB and best_name == "XGBoost"
m_val.fit(Xtr[~val_mask.values], (ytr[~val_mask.values].map(enc) if xgb_ else ytr[~val_mask.values]))
rows = []
for t in [.05, .1, .15, .2, .25, .3, .4, .5]:
    p, _ = hybrid_predict(m_val, Xtr[val_mask.values], t)
    yv = ytr[val_mask.values]
    pr, rc, _, _ = precision_recall_fscore_support(yv, p, labels=LABELS, zero_division=0)
    rows.append({"t_prohib": t, "f1_macro": f1_score(yv, p, average="macro"), "recall_PROH": rc[2],
                 "precision_PROH": pr[2], "biaya_rata2": avg_cost(yv, p)})
thr = pd.DataFrame(rows).round(4)
T = float(thr.sort_values(["biaya_rata2", "t_prohib"], ascending=[True, False]).t_prohib.iloc[0])
print(COST.rename_axis("aktual \\ prediksi"), "\n"); print(thr.to_string(index=False))
print("Ambang PROHIBITED terpilih (biaya rata-rata terendah di validasi Mei–Jun 2026):", T)

# %%
comp = []
for nm, p in [(f"{best_name} (argmax)", preds[best_name]),
              ("Guardrail aturan saja", np.array(LABELS)[guardrail(Xte)]),
              (f"Hibrida: guardrail + {best_name} + ambang {T}", hybrid_predict(best, Xte, T)[0])]:
    pr, rc, f1, _ = precision_recall_fscore_support(yte, p, labels=LABELS, zero_division=0)
    comp.append({"sistem": nm, "f1_macro": f1_score(yte, p, average="macro"), "biaya_rata2": avg_cost(yte, p), "recall_PROH": rc[2],
                 "precision_PROH": pr[2], "recall_REST": rc[1], "precision_ALLO": pr[0]})
comp_df = pd.DataFrame(comp).set_index("sistem").round(3)
hyb_pred, P_te = hybrid_predict(best, Xte, T)
missed = test[(yte.values == "PROHIBITED") & (hyb_pred == "ALLOWED")]
print("Barang PROHIBITED yang diprediksi ALLOWED oleh sistem hibrida:", len(missed), "dari", (yte == "PROHIBITED").sum())
print("Kerugian yang berpotensi dicegah (barang PROHIBITED/RESTRICTED yang ditandai berisiko oleh sistem):",
      rp(test.kerugian_idr[(hyb_pred != "ALLOWED") & (yte.values != "ALLOWED")].sum()), "dari total",
      rp(test.kerugian_idr.sum()), "pada periode uji")
comp_df

# %% [markdown]
# ### 4.4 Apa yang dipelajari model? (permutation importance per kolom asli)

# %%
from sklearn.inspection import permutation_importance
sub = Xte.sample(2500, random_state=1); ysub = yte.loc[sub.index]
y_eval = ysub.map(enc) if (HAS_XGB and best_name == "XGBoost") else ysub
pi = permutation_importance(best, sub, y_eval, scoring="f1_macro", n_repeats=4, random_state=0, n_jobs=1)
imp = pd.Series(pi.importances_mean, index=sub.columns).sort_values(ascending=False).head(15)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.barh(imp.index[::-1], imp.values[::-1], color=SERIES[0], edgecolor="white", linewidth=2)
ax.set_xlabel("penurunan macro-F1 saat kolom diacak"); ax.set_title(f"Permutation importance — {best_name}")
plt.show()

# %% [markdown]
# ### 4.5 Analisis kesalahan — aturan mana yang paling sulit dikenali?

# %%
err = test.assign(pred=hyb_pred)
err = err[err.pred != err.label_risiko].copy()
er = err.assign(rule=err.alasan_risiko.fillna("(ALLOWED)").str.split(";").str[0])
tot = test.assign(rule=test.alasan_risiko.fillna("(ALLOWED)").str.split(";").str[0]).rule.value_counts()
erate = (er.rule.value_counts() / tot).dropna().sort_values(ascending=False)
summary = pd.DataFrame({"n_salah": er.rule.value_counts(), "n_total": tot, "error_rate": erate}).dropna()
print(summary.sort_values("n_salah", ascending=False).head(10).round(3))
print("\nContoh kesalahan:")
err[["nama_barang", "arah_pengiriman", "channel", "jumlah", "mengandung_daging", "izin_edar",
     "rasio_harga_vs_referensi", "label_risiko", "pred", "alasan_risiko"]].sample(8, random_state=3)

# %% [markdown]
# ### 4.6 Simpan model & fungsi inferensi untuk REST API
# Fungsi `predict_risk()` menerima JSON hasil ekstraksi Gen AI dan mengembalikan label, probabilitas, skor risiko 0–100, dan pemicu guardrail — siap dibungkus endpoint FastAPI `/predict` oleh tim.

# %%
import joblib, os
final = __import__("sklearn").base.clone(best)
xall = add_feats(df[[TEXT] + CAT + NUM]); yall = df.label_risiko
final.fit(xall, yall.map(enc) if (HAS_XGB and best_name == "XGBoost") else yall)
os.makedirs("model", exist_ok=True)
joblib.dump({"model": final, "threshold_prohibited": T, "features": [TEXT] + CAT + NUM, "labels": LABELS,
             "model_name": best_name, "trained_rows": len(df)}, "model/risk_model.joblib")
print("Tersimpan: model/risk_model.joblib")

DEFAULTS = {"channel": "kargo_konsolidasi", "satuan": "pcs", "bentuk_barang": "padat", "mengandung_baterai": "tidak",
            "mengandung_daging": "tidak_diketahui", "jenis_kemasan": "tidak_diketahui", "izin_edar": "tidak_relevan",
            "tier_merek": "non_brand", "segmen_pelanggan": "pekerja_migran", "volume_total_ml": np.nan,
            "kadar_alkohol_pct": 0.0, "kapasitas_baterai_wh": np.nan, "rasio_harga_vs_referensi": 1.0,
            "jumlah_item_order": 1, "total_pcs_kosmetik_order": 0, "total_berat_pangan_order_kg": 0.0}

def predict_risk(item: dict, bundle=None):
    bundle = bundle or joblib.load("model/risk_model.joblib")
    row = {**DEFAULTS, **item}
    row.setdefault("nilai_total_usd", row.get("harga_satuan_idr", 0) * row.get("jumlah", 1) / 16500)
    row.setdefault("nilai_order_usd", row["nilai_total_usd"])
    X = add_feats(pd.DataFrame([row])[bundle["features"]])
    lab, P = hybrid_predict(bundle["model"], X, bundle["threshold_prohibited"])
    g = guardrail(X)[0]
    return {"label_risiko": lab[0], "probabilitas": dict(zip(LABELS, P[0].round(3).tolist())),
            "skor_risiko": round(float(100 * (0.5 * P[0, 1] + P[0, 2])), 1),
            "guardrail_terpicu": LABELS[g] if g else None,
            "aksi_disarankan": {"ALLOWED": "Lanjut, status Pending untuk approve admin",
                                "RESTRICTED": "Cek dokumen/izin/kuantitas; info biaya & syarat ke pelanggan",
                                "PROHIBITED": "Tolak / eskalasi ke Admin WhatsApp"}[lab[0]]}

contoh = [
    {"nama_barang": "rendang sapi", "kategori": "makanan_minuman", "arah_pengiriman": "ID_KR", "jumlah": 3,
     "satuan": "pack", "harga_satuan_idr": 85000, "berat_kg": .75, "mengandung_daging": "ya_sapi",
     "jenis_kemasan": "pabrikan_berlabel", "total_berat_pangan_order_kg": .75},
    {"nama_barang": "keripik singkong balado", "kategori": "makanan_minuman", "arah_pengiriman": "ID_KR", "jumlah": 4,
     "satuan": "pack", "harga_satuan_idr": 25000, "berat_kg": .8, "mengandung_daging": "tidak",
     "jenis_kemasan": "pabrikan_berlabel", "total_berat_pangan_order_kg": 1.0},
    {"nama_barang": "power bank", "kategori": "elektronik", "arah_pengiriman": "KR_ID", "jumlah": 1, "satuan": "unit",
     "harga_satuan_idr": 400000, "berat_kg": .3, "mengandung_baterai": "ya_lepas", "segmen_pelanggan": "pembeli_personal"},
    {"nama_barang": "serum korea", "kategori": "kosmetik_perawatan", "arah_pengiriman": "KR_ID", "jumlah": 30,
     "harga_satuan_idr": 250000, "berat_kg": 3.0, "izin_edar": "ya", "segmen_pelanggan": "reseller",
     "total_pcs_kosmetik_order": 30, "tier_merek": "premium"},
    {"nama_barang": "parfum", "kategori": "kosmetik_perawatan", "arah_pengiriman": "ID_KR", "channel": "pos_ems",
     "jumlah": 1, "satuan": "btl", "harga_satuan_idr": 200000, "berat_kg": .25, "bentuk_barang": "cair",
     "volume_total_ml": 50, "tier_merek": "premium"},
]
bundle = joblib.load("model/risk_model.joblib")
for c in contoh:
    print(f"{c['nama_barang']:<15} {c['arah_pengiriman']} →", json.dumps(predict_risk(c, bundle), ensure_ascii=False))

# %% [markdown]
# ## 5. Kesimpulan & langkah berikutnya
# **Hasil model (uji Jul–Nov 2026, 4.986 baris)**
#
# | Model | macro-F1 | Recall PROHIBITED | Precision PROHIBITED |
# |---|---|---|---|
# | Baseline mayoritas | 0,220 | 0,000 | – |
# | Logistic Regression | 0,918 | 0,969 | 0,927 |
# | Random Forest | 0,961 | 0,959 | 0,964 |
# | **HistGradientBoosting** | **0,977** | 0,975 | 0,979 |
# | **Hibrida (guardrail + HGB + ambang 0,4)** | 0,976 | **0,978** | 0,974 |
#
# - **Sistem yang direkomendasikan: hibrida.** macro-F1 setara model terbaik, tetapi biaya bisnis rata-rata paling rendah (0,064 vs 0,068) dan hanya 8 dari 775 barang PROHIBITED yang diprediksi ALLOWED. Guardrail menjamin aturan pasti (Wh > 100, alkohol > 70%, batas kuantitas per order, ambang nilai) **selalu** dipatuhi walau model berubah.
# - `nama_barang` adalah fitur terpenting, disusul jumlah, channel, dan total pcs kosmetik per order. Artinya **kualitas ekstraksi nama barang oleh Gen AI menentukan kualitas prediksi** → prompt ekstraksi wajib mempertahankan nama barang spesifik (mis. "rendang sapi", bukan hanya "makanan").
# - Kesalahan tersisa terkonsentrasi pada risiko yang **tidak terlihat dari teks**: makanan rumahan, barang palsu, bahan terlarang tersembunyi (BKO/merkuri), ramyeon berekstrak daging, dan barang CITES. Kasus ini harus tetap lewat review admin dan ditambah sinyal baru (foto label, nomor izin edar BPOM/MFDS).
#
# **Keterbatasan (wajib disebut di README/laporan)**
# - Skor tinggi adalah **batas atas** karena label dibuat dari aturan yang sama dengan yang membentuk fitur. Pada data riil, ekspektasi lebih rendah — ukur ulang setelah ada data admin.
# - Beberapa aturan belum terverifikasi dari sumber primer (lihat bagian *Keterbatasan* di laporan regulasi): batas pemakaian pribadi resmi Korea, perlakuan alkohol/rokok/vape dalam barang kiriman ke Indonesia, aturan Korea Post untuk baterai (halaman resmi tidak dapat diakses), status gaharu/sarang walet/ikan asin. Label untuk kasus ini dipilih konservatif dan ditandai `[ASUMSI]` di `src/rules.py`. Contoh dampaknya: **kerupuk udang** menjadi barang berisiko #1 di Pareto hanya karena aturan perikanan yang belum terverifikasi (`KR_SEAFOOD`) — ini prioritas pertama untuk dikonfirmasi ke MFDS/NFQS atau forwarder sebelum dipakai di produksi.
# - Status bea cukai, kerugian, musiman, dan segmen adalah simulasi.
#
# **Langkah berikutnya**
# 1. Bungkus `predict_risk()` sebagai endpoint FastAPI `/predict` (input = JSON ekstraksi Gen AI + agregat order dari Back-End).
# 2. Simpan keputusan admin (Approve/Edit/Hapus + alasan) sebagai **label nyata**; latih ulang bulanan dan bandingkan dengan model sintetis.
# 3. Pantau *drift*: porsi `tidak_diketahui`, distribusi kategori, dan recall PROHIBITED per bulan.
# 4. Perbarui `src/rules.py` setiap ada regulasi baru (simpan tanggal berlaku aturan), lalu regenerasi data dan latih ulang.
