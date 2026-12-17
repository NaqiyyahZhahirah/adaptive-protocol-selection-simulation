import json
import nbformat as nbf
from pathlib import Path

root = Path(__file__).resolve().parent
outdir = root / "bab4_final_output"
outdir.mkdir(exist_ok=True)
(outdir / "tabel").mkdir(exist_ok=True)
(outdir / "gambar").mkdir(exist_ok=True)
(outdir / "ringkasan").mkdir(exist_ok=True)

nb = nbf.v4.new_notebook()
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3"},
}

def md(text):
    nb.cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    nb.cells.append(nbf.v4.new_code_cell(text))

md("""# Notebook Analisis Final — Adaptive Protocol Selection

Notebook ini ditujukan untuk BAB IV. Seluruh angka berasal dari CSV eksperimen final dan kode project. Notebook tidak mengubah data mentah atau menjalankan simulasi ulang.

**Rumusan masalah:** RM1 karakterisasi MQTT/CoAP; RM2 perilaku mekanisme adaptif; RM3 perbandingan adaptive dengan MQTT QoS 1 dan CoAP CON.

**Prinsip interpretasi:** unit utama run atau pasangan seed; pesan hanya digunakan untuk statistik deskriptif per run atau visualisasi per pesan; tidak ada klaim signifikansi inferensial dengan lima seed.
""")

code("""from pathlib import Path
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import t as student_t

PROJECT = Path.cwd().resolve()
if not (PROJECT / "simulation" / "config.py").is_file() and (PROJECT.parent / "simulation" / "config.py").is_file():
    PROJECT = PROJECT.parent.resolve()

CHAR_DIR = PROJECT / "results_full" / "characterization"
COMP_DIR = PROJECT / "results_no_override" / "comparative"
TABLE_DIR = PROJECT / "bab4_final_output" / "tabel"
FIG_DIR = PROJECT / "bab4_final_output" / "gambar"
SUMMARY_DIR = PROJECT / "bab4_final_output" / "ringkasan"
TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)
SUMMARY_DIR.mkdir(parents=True, exist_ok=True)
for d in (TABLE_DIR, FIG_DIR):
    for p in d.iterdir():
        if p.is_file():
            p.unlink()

pd.set_option("display.max_columns", 100)
sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams.update({"font.size": 10, "figure.dpi": 150, "savefig.dpi": 300})

print("PROJECT:", PROJECT)
print("CHAR:", CHAR_DIR)
print("COMP:", COMP_DIR)
""")

md("""## 1. Persiapan dan Validasi Data

### Tujuan
Memastikan skema, kelengkapan run, jumlah pesan, duplikasi, missing value, dan kombinasi skenario/kondisi/seed sesuai desain sebelum analisis RM1-RM3.

### Desain yang divalidasi
- Karakterisasi: 5 konfigurasi × 9 kondisi statis × 5 seed = 225 run dan 135.000 pesan.
- Komparatif: 3 skenario × (9 kondisi statis + dynamic) × 5 seed = 150 run dan 90.000 pesan.
- `DATA_SEED=0`, sehingga 600 pesan yang sama dipakai; seed 1-5 terutama mengubah keacakan kondisi jaringan.
""")

code("""char_runs = pd.read_csv(CHAR_DIR / "runs.csv")
char_msgs = pd.read_csv(CHAR_DIR / "messages.csv")
comp_runs = pd.read_csv(COMP_DIR / "runs.csv")
comp_msgs = pd.read_csv(COMP_DIR / "messages.csv")
diag_path = COMP_DIR / "diagnostics_v4.csv"
comp_diag = pd.read_csv(diag_path) if diag_path.exists() else None

RUN_REQUIRED = ["run_id","scenario","condition","seed","n_sent","n_recv","payload_bytes_total","wire_total"]
MSG_REQUIRED = ["run_id","scenario","condition","seed","node","msg_id","seq","category","pm25_24h","protocol","acked","success","latency_ms","payload_bytes"]

def validate_dataset(runs, msgs, expected_runs, expected_messages, name):
    missing_run = sorted(set(RUN_REQUIRED)-set(runs.columns))
    missing_msg = sorted(set(MSG_REQUIRED)-set(msgs.columns))
    dup_runs = int(runs["run_id"].duplicated().sum()) if "run_id" in runs else np.nan
    dup_msg_keys = int(msgs.duplicated(subset=["run_id","msg_id"]).sum()) if {"run_id","msg_id"}.issubset(msgs) else np.nan
    per_run = msgs.groupby("run_id").size()
    cat_per_run = msgs.groupby(["run_id","category"]).size().groupby(level=0).apply(lambda s: sorted(s.astype(int).tolist()))
    bad_600 = int((per_run != 600).sum())
    bad_cat = int(cat_per_run.apply(lambda v: sorted(v)!=[200,200,200]).sum()) if len(cat_per_run) else np.nan
    return pd.DataFrame([{
        "dataset": name,
        "run_ditemukan": len(runs),
        "run_unik": runs["run_id"].nunique() if "run_id" in runs else np.nan,
        "run_duplikat": dup_runs,
        "run_diharapkan": expected_runs,
        "baris_messages": len(msgs),
        "messages_diharapkan": expected_messages,
        "duplikat_run_msg": dup_msg_keys,
        "run_bukan_600_pesan": bad_600,
        "run_bukan_200_per_kategori": bad_cat,
        "seed": sorted(runs["seed"].dropna().unique().tolist()) if "seed" in runs else [],
        "kolom_run_hilang": "; ".join(missing_run) or "-",
        "kolom_messages_hilang": "; ".join(missing_msg) or "-",
        "missing_messages_total": int(msgs.isna().sum().sum()),
    }])

validation = pd.concat([
    validate_dataset(char_runs, char_msgs, 225, 135000, "Karakterisasi"),
    validate_dataset(comp_runs, comp_msgs, 150, 90000, "Komparatif"),
], ignore_index=True)
display(validation)
validation.to_csv(TABLE_DIR/"validasi_dataset.csv", index=False)
validation.to_markdown(TABLE_DIR/"validasi_dataset.md", index=False)

print("Durasi maksimum per skenario:")
display(comp_runs.groupby("scenario", as_index=False)["duration_s"].agg(["count","mean","max"]).reset_index())
print("Karakterisasi:")
display(char_runs.groupby("scenario", as_index=False)["duration_s"].agg(["count","mean","max"]).reset_index())

incomplete = ((validation["run_ditemukan"] != validation["run_diharapkan"]) |
              (validation["baris_messages"] != validation["messages_diharapkan"]) |
              (validation["run_bukan_600_pesan"] > 0) |
              (validation["run_bukan_200_per_kategori"] > 0))
if incomplete.any():
    print("DATA BELUM LENGKAP")
else:
    print("DATA LENGKAP SESUAI JUMLAH DESAIN")
""")

md("""### Keterbatasan data yang terverifikasi
- Hasil diagnostik hanya tersedia untuk skenario adaptive pada komparatif.
- Data karakterisasi tidak memiliki diagnostik adaptive.
- Data mentah CAIDA yang dipakai untuk profil jaringan tidak tersedia pada struktur project saat ini, sehingga notebook tidak membuat angka karakteristik CAIDA baru dari hasil lama.
- Nilai seed tidak boleh diperlakukan sebagai lima sampel independen dari data PM2.5 karena `DATA_SEED=0`.
""")

md("""## 2. Karakteristik Data dan Kondisi Jaringan

### Tujuan
Memahami distribusi PM2.5, node/kategori, dan parameter kondisi jaringan. Tidak ada klaim bahwa retry/failure CAIDA setara loss aktual eksperimen.
""")

code("""payload_path = PROJECT / "OpenAQ-dataset" / "data" / "pm25_payload.csv"
pm = pd.read_csv(payload_path)
pm["timestamp"] = pd.to_datetime(pm["timestamp"], utc=True)
pm = pm.sort_values(["location","timestamp"])
pm["pm25_24h"] = pm.groupby("location", group_keys=False).apply(
    lambda g: g.set_index("timestamp")["pm25"].rolling("24h", min_periods=18).mean().reset_index(drop=True)
) if False else np.nan

# hitung rolling secara eksplisit agar indeks tetap jelas
roll_rows = []
for loc,g in pm.groupby("location"):
    gg=g.sort_values("timestamp").set_index("timestamp")
    rr=gg["pm25"].rolling("24h",min_periods=18).mean()
    for ts,v in rr.items():
        roll_rows.append({"location":loc,"timestamp":ts,"pm25":float(gg.loc[ts,"pm25"]),"pm25_24h":float(v)})
roll = pd.DataFrame(roll_rows).dropna()
roll["category"] = np.where(roll["pm25_24h"]<=15,"Normal",
                             np.where(roll["pm25_24h"]<=37.5,"Warning","Critical"))

node_cat = roll.groupby(["location","category"]).size().rename("jumlah").reset_index()
node_cat["persen"] = node_cat["jumlah"]/node_cat.groupby("location")["jumlah"].transform("sum")*100
display(node_cat)
node_cat.to_csv(TABLE_DIR/"karakteristik_pm25_node.csv",index=False)
node_cat.to_markdown(TABLE_DIR/"karakteristik_pm25_node.md",index=False)

fig,ax=plt.subplots(figsize=(11,5))
piv=node_cat.pivot(index="location",columns="category",values="jumlah").fillna(0).reindex(columns=["Normal","Warning","Critical"])
piv.plot(kind="bar",stacked=True,ax=ax,color=["#70ad47","#ffc000","#c00000"])
ax.set_title("Distribusi kategori PM2.5 per node (rata-rata bergulir 24 jam)")
ax.set_xlabel("Node"); ax.set_ylabel("Jumlah observasi"); ax.tick_params(axis="x",rotation=30)
ax.legend(title="Kategori"); fig.tight_layout()
fig.savefig(FIG_DIR/"karakteristik_pm25_node.png",bbox_inches="tight")
plt.show()

conditions = pd.MultiIndex.from_product([["low","medium","high"],["low","medium","high"]],names=["delay","loss"])
cond_table = pd.DataFrame(index=conditions).reset_index()
cond_table["condition"]=[f"d{x.delay}_l{x.loss}" for x in cond_table.itertuples()]
display(cond_table)
cond_table.to_csv(TABLE_DIR/"kombinasi_kondisi_jaringan.csv",index=False)

caida_dirs=[PROJECT/"CAIDA-dataset"/"results",PROJECT/"CAIDA-dataset"/"raw"]
print("Data CAIDA hasil mentah/hasil yang tersedia:", [str(p) for p in caida_dirs if p.exists()])
print("CAIDA samples tidak tersedia pada root saat ini: analisis profil/kuantil tidak dihitung.")
""")

md("""### Dasar kondisi jaringan
Parameter tetap dari konfigurasi:

- Delay/RTT: rendah 0–58,4 ms; sedang 58,4–218,6 ms; tinggi 218,6–358,8 ms.
- Loss sintetik: rendah 0–5%; sedang 5–15%; tinggi 15–30%.
- Pada UDP/CoAP, injector dapat membuang datagram dan menambah delay.
- Pada TCP/MQTT, implementasi memakai penalti delay/retransmission pada stream TCP, bukan packet loss IP/TCP identik terhadap UDP.
- `loss` CAIDA tidak dihitung ulang karena data profil mentah/turunan tidak tersedia pada root saat ini.

Mode dynamic mengubah kondisi tiap 60 pesan global.
""")

code("""# Metrik run
def numeric(s):
    return pd.to_numeric(s, errors="coerce")

def run_metrics(runs, msgs):
    lat = (msgs.assign(latency_ms=numeric(msgs["latency_ms"]))
           .loc[lambda x: (numeric(x["success"])==1) & x["latency_ms"].notna()]
           .groupby("run_id")["latency_ms"]
           .agg(["median","mean",lambda s:s.quantile(.95),"count"]))
    lat.columns=["latency_median","latency_mean","latency_p95","n_latency"]
    base=runs.copy()
    for c in ["n_sent","n_recv","payload_bytes_total","wire_total"]:
        base[c]=numeric(base[c])
    base["not_received"]=base["n_sent"]-base["n_recv"]
    base["pdr_pct"]=np.where(base["n_sent"]>0,100*base["n_recv"]/base["n_sent"],np.nan)
    ack=msgs.assign(acked=numeric(msgs["acked"])).groupby("run_id")["acked"].mean()*100
    base=base.merge(ack.rename("ack_pct"),on="run_id",how="left")
    base=base.merge(lat,on="run_id",how="left")
    base["overhead_pct"]=np.where(base["wire_total"]>0,
        100*(base["wire_total"]-base["payload_bytes_total"])/base["wire_total"],np.nan)
    base["bytes_per_delivered"]=np.where(base["n_recv"]>0,base["wire_total"]/base["n_recv"],np.nan)
    return base

char_rm=run_metrics(char_runs,char_msgs)
comp_rm=run_metrics(comp_runs,comp_msgs)

def ci_summary(df, group_cols, metrics):
    rows=[]
    for keys,g in df.groupby(group_cols,dropna=False):
        if not isinstance(keys,tuple): keys=(keys,)
        row=dict(zip(group_cols,keys))
        for m in metrics:
            s=numeric(g[m]).dropna()
            n=len(s)
            mean=float(s.mean()) if n else np.nan
            sd=float(s.std(ddof=1)) if n>1 else np.nan
            ci=student_t.ppf(.975,n-1)*sd/np.sqrt(n) if n>1 else np.nan
            row[m+"_n"]=n; row[m+"_mean"]=mean; row[m+"_sd"]=sd
            row[m+"_ci95"]=ci
        rows.append(row)
    return pd.DataFrame(rows)

print("char_rm",char_rm.shape,"comp_rm",comp_rm.shape)
""")

md("""## 3. RM1 — Karakterisasi MQTT dan CoAP

### Tujuan
Menilai PDR, ACK, latensi, dan overhead terhitung pada 225 run karakterisasi.

PDR dihitung dari collector (`success`), sedangkan rasio ACK dihitung terpisah dari `acked`. Mereka tidak sama dengan definisi yang sama.
""")

code("""rm1_summary=ci_summary(char_rm,["scenario","condition"],
    ["pdr_pct","not_received","ack_pct","latency_median","latency_mean","latency_p95","overhead_pct","bytes_per_delivered"])
display(rm1_summary)
rm1_summary.to_csv(TABLE_DIR/"rm1_ringkasan_run.csv",index=False)
rm1_summary.to_markdown(TABLE_DIR/"rm1_ringkasan_run.md",index=False)

order=["mqtt_qos0","mqtt_qos1","mqtt_qos2","coap_non","coap_con"]
labels={"mqtt_qos0":"MQTT QoS 0","mqtt_qos1":"MQTT QoS 1","mqtt_qos2":"MQTT QoS 2","coap_non":"CoAP NON","coap_con":"CoAP CON"}

fig,axes=plt.subplots(1,2,figsize=(14,5),sharey=False)
for metric,ax in zip(["pdr_pct","ack_pct"],axes):
    piv=char_rm.pivot_table(index="condition",columns="scenario",values=metric,aggfunc="mean").reindex(columns=order)
    piv.rename(columns=labels).plot(ax=ax,marker="o",linewidth=1)
    ax.set_title("PDR collector" if metric=="pdr_pct" else "Rasio ACK")
    ax.set_ylabel("%"); ax.set_xlabel("Kondisi"); ax.tick_params(axis="x",rotation=60)
    ax.legend(bbox_to_anchor=(1.02,1),loc="upper left",fontsize=8)
fig.suptitle("RM1.1 — Reliability dan ACK (rata-rata run; n=5 seed per sel)")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm1_reliability_ack.png",bbox_inches="tight"); plt.show()

fig,axes=plt.subplots(2,1,figsize=(14,9),sharex=True)
for ax,metric,title in [(axes[0],"latency_median","Median latensi"),(axes[1],"latency_p95","P95 latensi")]:
    piv=char_rm.pivot_table(index="condition",columns="scenario",values=metric,aggfunc="mean").reindex(columns=order)
    piv.rename(columns=labels).plot(ax=ax,marker="o",linewidth=1)
    ax.set_title(title); ax.set_ylabel("ms"); ax.tick_params(axis="x",rotation=60)
    ax.legend(bbox_to_anchor=(1.01,1),loc="upper left",fontsize=8)
fig.suptitle("RM1.2 — Latensi per run, dihitung sebelum dirata-rata antar-seed")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm1_latency_median_p95.png",bbox_inches="tight"); plt.show()

fig,axes=plt.subplots(2,1,figsize=(14,9),sharex=True)
for ax,metric,title in [(axes[0],"overhead_pct","Overhead komunikasi terhitung"),(axes[1],"bytes_per_delivered","Byte jaringan terhitung per pesan diterima")]:
    piv=char_rm.pivot_table(index="condition",columns="scenario",values=metric,aggfunc="mean").reindex(columns=order)
    piv.rename(columns=labels).plot(ax=ax,marker="o",linewidth=1)
    ax.set_title(title); ax.set_ylabel("%" if metric=="overhead_pct" else "byte/pesan")
    ax.tick_params(axis="x",rotation=60); ax.legend(bbox_to_anchor=(1.01,1),loc="upper left",fontsize=8)
fig.suptitle("RM1.3 — Pencatatan Network Injector, bukan packet capture")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm1_overhead.png",bbox_inches="tight"); plt.show()
""")

md("""**Interpretasi RM1.1-RM1.3:** isi tabel/grafik harus dibaca dari output aktual, bukan ditulis dari asumsi. PDR dan ACK ditampilkan terpisah. Latensi median/P95 adalah statistik per run, bukan gabungan seluruh pesan.

**Keterbatasan:** wire bytes berasal pemodelan/pencatatan injector dan perlakuan UDP berbeda dari TCP. Overhead/byte tidak boleh disebut packet capture atau overhead protokol teoretis.
""")

code("""# RM1.4 pengaruh delay/loss: rata-rata run pada low -> high pada level pasangan
char_effect=[]
for sc,g in char_rm.groupby("scenario"):
    def parse(c):
        d,l=c.split("_")
        return d[1:],l[1:]
    tmp=g.copy(); tmp[["delay","loss"]] = pd.DataFrame(tmp["condition"].map(parse).tolist(),index=tmp.index)
    for loss in ["low","medium","high"]:
        for metric in ["latency_median","latency_p95"]:
            a=tmp[(tmp.loss==loss)&(tmp.delay=="low")][metric].mean()
            b=tmp[(tmp.loss==loss)&(tmp.delay=="high")][metric].mean()
            char_effect.append({"scenario":sc,"loss":loss,"metric":metric,"low_delay_mean":a,"high_delay_mean":b,"selisih_high_minus_low":b-a})
    for delay in ["low","medium","high"]:
        for metric in ["latency_median","latency_p95"]:
            a=tmp[(tmp.delay==delay)&(tmp.loss=="low")][metric].mean()
            b=tmp[(tmp.delay==delay)&(tmp.loss=="high")][metric].mean()
            char_effect.append({"scenario":sc,"delay":delay,"metric":metric,"low_loss_mean":a,"high_loss_mean":b,"selisih_high_minus_low":b-a})
char_effect=pd.DataFrame(char_effect)
display(char_effect)
char_effect.to_csv(TABLE_DIR/"rm1_pengaruh_variasi_jaringan.csv",index=False)
char_effect.to_markdown(TABLE_DIR/"rm1_pengaruh_variasi_jaringan.md",index=False)

agg=char_rm.groupby("scenario")[["pdr_pct","ack_pct","latency_median","latency_mean","latency_p95","overhead_pct","bytes_per_delivered"]].agg(["mean","std","count"])
display(agg)
agg.to_csv(TABLE_DIR/"rm1_agregat_semua_kondisi.csv")
""")

md("""## 4. RM2 — Perilaku Mekanisme Adaptif

### Tujuan
Mengukur keputusan aktual adaptive dari diagnostics, membandingkannya menurut kritikalitas dan kondisi, memeriksa estimator, cold start, respons dinamis, dan sensitivitas threshold.

Tidak ada Priority Override: semua kategori diputuskan engine. Loss estimator adalah estimasi kegagalan percobaan pertama/failure ratio, bukan packet loss aktual.
""")

code("""if comp_diag is None:
    raise RuntimeError("diagnostics_v4.csv tidak tersedia")

adaptive_diag=comp_diag[comp_diag["run_id"].str.contains("-adaptive-",na=False)].copy()
adaptive_diag["estimator_rtt_ms"]=numeric(adaptive_diag["estimator_rtt_ms"])
adaptive_diag["estimator_delivery_failure_pct"]=numeric(adaptive_diag["estimator_delivery_failure_pct"])
adaptive_diag["category"]=adaptive_diag["category"].astype(str).str.lower().map({
    "normal":"Normal","warning":"Warning","critical":"Critical"
}).fillna(adaptive_diag["category"])

adaptive_diag["protocol_label"]=adaptive_diag["protocol"].map({"mqtt_qos1":"MQTT QoS 1","coap_con":"CoAP CON"}).fillna(adaptive_diag["protocol"])
dec_run=adaptive_diag.groupby(["run_id","condition","seed","category","protocol_label"]).size().rename("jumlah").reset_index()
dec_run["proporsi"]=dec_run["jumlah"]/dec_run.groupby(["run_id","category"])["jumlah"].transform("sum")*100
dec_summary=ci_summary(dec_run,["condition","category","protocol_label"],["proporsi"])
display(dec_summary)
dec_summary.to_csv(TABLE_DIR/"rm2_keputusan_per_kondisi_kategori.csv",index=False)
dec_summary.to_markdown(TABLE_DIR/"rm2_keputusan_per_kondisi_kategori.md",index=False)

piv=dec_run.pivot_table(index=["condition","category"],columns="protocol_label",values="proporsi",aggfunc="mean").fillna(0)
fig,ax=plt.subplots(figsize=(13,7))
cats=["Normal","Warning","Critical"]
protocols=["CoAP CON","MQTT QoS 1"]
for (condition,cat),row in piv.groupby(level=[0,1]):
    pass
piv.loc[(slice(None),"Critical"),:].plot(kind="bar",stacked=True,ax=ax,color=["#70ad47","#5b9bd5"])
ax.set_title("RM2.1 — Proporsi keputusan Critical (rata-rata run)")
ax.set_ylabel("%"); ax.set_xlabel("Kondisi × kategori"); ax.tick_params(axis="x",rotation=60)
fig.tight_layout(); fig.savefig(FIG_DIR/"rm2_decisions_critical.png",bbox_inches="tight"); plt.show()

# seluruh kategori stacked bar per condition
pv=dec_run.pivot_table(index=["condition","category"],columns="protocol_label",values="proporsi",aggfunc="mean").fillna(0)
for protocol in protocols:
    if protocol not in pv.columns: pv[protocol]=0
pv=pv[protocols]
fig,axes=plt.subplots(3,1,figsize=(13,10),sharex=True)
for ax,cat in zip(axes,cats):
    sub=pv.xs(cat,level="category")
    sub.plot(kind="bar",stacked=True,ax=ax,color=["#70ad47","#5b9bd5"],legend=False)
    ax.set_title(cat); ax.set_ylabel("%")
    ax.tick_params(axis="x",rotation=60)
axes[-1].legend(protocols,bbox_to_anchor=(1.01,1),loc="upper left")
fig.suptitle("RM2.1 — Distribusi keputusan adaptive menurut kategori dan kondisi")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm2_decisions_category.png",bbox_inches="tight"); plt.show()
""")

md("""### Estimator dan cold start
RTT estimator adalah median pengamatan ACK controller. Failure estimator adalah rasio kegagalan percobaan pertama yang ditransformasikan loss ekuivalen per arah dalam implementasi. Nilai estimator dapat dipengaruhi timeout, antrean, retransmission, dan tidak harus sama dengan parameter injeksi.
""")

code("""est_run=adaptive_diag.groupby(["run_id","condition","seed"]).agg(
    rtt_median=("estimator_rtt_ms","median"),
    failure_median=("estimator_delivery_failure_pct","median"),
).reset_index()
est_summary=ci_summary(est_run,["condition"],["rtt_median","failure_median"])
display(est_summary)
est_summary.to_csv(TABLE_DIR/"rm2_estimator_per_kondisi.csv",index=False)
est_summary.to_markdown(TABLE_DIR/"rm2_estimator_per_kondisi.md",index=False)

fig,axes=plt.subplots(2,1,figsize=(13,8),sharex=True)
for ax,m,title in [(axes[0],"rtt_median","Median estimasi RTT berbasis ACK"),(axes[1],"failure_median","Median estimasi kegagalan percobaan pertama")]:
    est_run.groupby("condition")[m].mean().plot(kind="bar",ax=ax,color="#5b9bd5")
    ax.set_title(title); ax.set_ylabel("ms" if m=="rtt_median" else "%")
    ax.tick_params(axis="x",rotation=60)
fig.suptitle("RM2.3 — Ringkasan estimator per kondisi (median run, kemudian antar-seed)")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm2_estimator_summary.png",bbox_inches="tight"); plt.show()

# cold start berdasarkan data aktual
adaptive_msgs=comp_msgs[comp_msgs.scenario=="adaptive"].merge(
    adaptive_diag[["run_id","msg_id","node","seq","estimator_window_size","protocol","score","estimator_rtt_ms","estimator_delivery_failure_pct"]],
    on=["run_id","msg_id","node","seq"],how="left",suffixes=("","_diag")
)
adaptive_msgs["estimator_window_size"]=numeric(adaptive_msgs["estimator_window_size"])
for c in ["protocol","score"]:
    if c+"_diag" in adaptive_msgs: adaptive_msgs[c]=adaptive_msgs[c+"_diag"].combine_first(adaptive_msgs[c])
first10=adaptive_msgs.sort_values(["run_id","node","t_send"]).groupby(["run_id","node"]).head(10)
cold=adaptive_msgs[adaptive_msgs["estimator_window_size"].fillna(-1)<=0]
print("Window kosong menurut nilai <=0:",len(cold),"baris")
print("10 pesan pertama per node:",len(first10),"baris")
display(first10.groupby(["run_id","protocol"]).size().head())
""")

code("""# RM2.4 time series representative adaptive dynamic
dyn_diag=adaptive_diag[adaptive_diag["run_id"].str.contains("-dynamic-",na=False)].copy()
dyn_run_medians=dyn_diag.groupby("seed")["estimator_rtt_ms"].median()
target=dyn_run_medians.mean()
rep_seed=int(dyn_run_medians.iloc[(dyn_run_medians-target).abs().argmin()])
rep_run=f"comp-adaptive-dynamic-s{rep_seed}"
rep=adaptive_msgs[(adaptive_msgs["run_id"]==rep_run)].copy()
if rep.empty:
    rep=comp_msgs[(comp_msgs.scenario=="adaptive")&(comp_msgs.run_id.str.contains("-dynamic-",na=False))].copy()
    rep_seed=int(rep["seed"].iloc[0]); rep_run=rep["run_id"].iloc[0]
if "estimator_rtt_ms" not in rep.columns:
    rep=rep.merge(
        adaptive_diag[["run_id","msg_id","node","seq","estimator_rtt_ms","estimator_delivery_failure_pct","protocol","score"]],
        on=["run_id","msg_id","node","seq"],how="left",suffixes=("","_diag2")
    )
    if "estimator_rtt_ms_diag2" in rep.columns:
        rep["estimator_rtt_ms"]=rep["estimator_rtt_ms_diag2"]
        rep["estimator_delivery_failure_pct"]=rep["estimator_delivery_failure_pct_diag2"]
rep=rep.sort_values("t_send")
print("Run representatif:",rep_run,"(seed terdekat dengan median RTT antar-seed dynamic)")

fig,axes=plt.subplots(4,1,figsize=(15,11),sharex=True)
x=np.arange(len(rep))
axes[0].plot(x,rep["estimator_rtt_ms"],lw=.8,color="#5b9bd5")
axes[0].set_ylabel("Estimasi RTT\\nms"); axes[0].set_title("Estimasi RTT berbasis ACK")
axes[1].plot(x,rep["estimator_delivery_failure_pct"],lw=.8,color="#c00000")
axes[1].set_ylabel("Estimasi kegagalan\\npercobaan pertama (%)"); axes[1].set_title("Estimasi failure ratio")
if "protocol_diag" in rep.columns:
    prot_series=rep["protocol_diag"].combine_first(rep["protocol"])
else:
    prot_series=rep["protocol"]
prot=prot_series.map({"mqtt_qos1":1,"coap_con":0})
axes[2].step(x,prot.where(prot.notna()),where="mid",lw=.8)
axes[2].set_yticks([0,1]); axes[2].set_yticklabels(["CoAP CON","MQTT QoS 1"]); axes[2].set_title("Keputusan protokol")
cond_code=pd.Categorical(rep["condition"]).codes
axes[3].plot(x,cond_code,lw=.8,color="#70ad47")
axes[3].set_title("Kondisi aktual tercatat pada messages (bukan kondisi raw dari injector)")
axes[3].set_ylabel("Kondisi"); axes[3].set_xlabel("Urutan penerimaan t_send")
axes[3].set_yticks([]); fig.suptitle("RM2.4 — Time series contoh run dynamic")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm2_dynamic_timeseries.png",bbox_inches="tight"); plt.show()
""")

code("""# RM2.6 sensitivitas threshold (analisis keputusan ulang; bukan eksperimen ulang)
score=numeric(adaptive_diag["score"])
threshold_rows=[]
for th in [40,50,60]:
    decision=np.where(score>th,"MQTT QoS 1","CoAP CON")
    counts=pd.Series(decision).value_counts(normalize=True)*100
    threshold_rows.append({"threshold":th,"CoAP CON %":counts.get("CoAP CON",0),"MQTT QoS 1 %":counts.get("MQTT QoS 1",0)})
threshold_df=pd.DataFrame(threshold_rows)
display(threshold_df)
threshold_df.to_csv(TABLE_DIR/"rm2_sensitivitas_threshold.csv",index=False)
threshold_df.to_markdown(TABLE_DIR/"rm2_sensitivitas_threshold.md",index=False)

threshold_df.plot(x="threshold",y=["CoAP CON %","MQTT QoS 1 %"],kind="bar",figsize=(9,5),color=["#70ad47","#5b9bd5"])
plt.title("RM2.6 — Sensitivitas mapping keputusan; performa counterfactual tidak tersedia")
plt.ylabel("% keputusan aktual diagnostics"); plt.xlabel("Threshold")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(FIG_DIR/"rm2_threshold_sensitivity.png",bbox_inches="tight")
plt.show()
print("Threshold 50 tetap konfigurasi utama. Threshold 40/60 tidak memiliki hasil eksperimen terpisah; tabel ini hanya menghitung ulang distribusi keputusan dari score diagnostics.")
""")

md("""## 5. RM3 — Adaptive vs Baseline

### Tujuan
Membandingkan adaptive, MQTT QoS 1 statis, dan CoAP CON statis pada kondisi statis dan dynamic. Perbandingan memakai pasangan seed.
""")

code("""comp_static=comp_rm[comp_rm["condition"]!="dynamic"].copy()
rm3_summary=ci_summary(comp_rm,["scenario","condition"],
    ["pdr_pct","not_received","ack_pct","latency_median","latency_mean","latency_p95","overhead_pct","bytes_per_delivered"])
display(rm3_summary)
rm3_summary.to_csv(TABLE_DIR/"rm3_ringkasan_run.csv",index=False)
rm3_summary.to_markdown(TABLE_DIR/"rm3_ringkasan_run.md",index=False)

fig,axes=plt.subplots(3,1,figsize=(14,11),sharex=True)
for ax,metric,title in [(axes[0],"pdr_pct","PDR collector"),(axes[1],"latency_median","Median latensi"),(axes[2],"overhead_pct","Overhead terhitung")]:
    piv=comp_rm.pivot_table(index="condition",columns="scenario",values=metric,aggfunc="mean")
    piv.rename(columns={"adaptive":"Adaptive","mqtt_qos1":"MQTT QoS 1","coap_con":"CoAP CON"}).plot(ax=ax,marker="o")
    ax.set_title(title); ax.set_ylabel("%" if metric!="latency_median" else "ms"); ax.tick_params(axis="x",rotation=60)
    ax.legend(bbox_to_anchor=(1.01,1),loc="upper left")
fig.suptitle("RM3.1-RM3.3 — Perbandingan skenario")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm3_comparison.png",bbox_inches="tight"); plt.show()

# paired delta
delta_rows=[]
for baseline in ["mqtt_qos1","coap_con"]:
    for metric in ["pdr_pct","latency_median","latency_p95","overhead_pct"]:
        a=comp_rm[comp_rm.scenario=="adaptive"].set_index(["condition","seed"])
        b=comp_rm[comp_rm.scenario==baseline].set_index(["condition","seed"])
        for (cond,seed),ar in a.iterrows():
            if (cond,seed) not in b.index: continue
            bv=b.loc[(cond,seed),metric]
            av=ar[metric]
            d=100*(av-bv)/bv if pd.notna(bv) and bv!=0 else np.nan
            delta_rows.append({"baseline":baseline,"condition":cond,"seed":seed,"metric":metric,"delta_rel_pct":d,"adaptive":av,"baseline_value":bv})
delta=pd.DataFrame(delta_rows)
display(delta.groupby(["baseline","metric"])["delta_rel_pct"].agg(["count","mean","median","std"]))
delta.to_csv(TABLE_DIR/"rm3_delta_berpasangan.csv",index=False)
delta.to_markdown(TABLE_DIR/"rm3_delta_berpasangan.md",index=False)

fig,axes=plt.subplots(2,2,figsize=(13,8))
for ax,(baseline,metric) in zip(axes.flat,[("mqtt_qos1","pdr_pct"),("mqtt_qos1","latency_median"),("coap_con","pdr_pct"),("coap_con","latency_median")]):
    sub=delta[(delta.baseline==baseline)&(delta.metric==metric)].dropna()
    sns.boxplot(data=sub,x="condition",y="delta_rel_pct",ax=ax)
    ax.axhline(0,color="black",lw=1); ax.tick_params(axis="x",rotation=70)
    ax.set_title(f"Δ adaptive vs {baseline} — {metric}")
    ax.set_ylabel("Δ relatif (%)"); ax.set_xlabel("")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm3_delta_paired.png",bbox_inches="tight"); plt.show()

dyn=comp_rm[comp_rm.condition=="dynamic"].copy()
fig,axes=plt.subplots(1,3,figsize=(14,5))
for ax,m,title in [(axes[0],"pdr_pct","PDR"),(axes[1],"latency_median","Median latensi"),(axes[2],"latency_p95","P95 latensi")]:
    sns.boxplot(data=dyn,x="scenario",y=m,ax=ax)
    ax.set_title(title); ax.set_xlabel(""); ax.set_ylabel("%" if m=="pdr_pct" else "ms")
fig.suptitle("RM3.7 — Kondisi dynamic: sebaran 5 seed")
fig.tight_layout(); fig.savefig(FIG_DIR/"rm3_dynamic_boxplot.png",bbox_inches="tight"); plt.show()
""")

code("""
# Tabel format Bab IV: mean ± SD antar-seed dan n seed valid.
conditions_static = [
    "dlow_llow","dlow_lmedium","dlow_lhigh",
    "dmedium_llow","dmedium_lmedium","dmedium_lhigh",
    "dhigh_llow","dhigh_lmedium","dhigh_lhigh",
]
rm1_scenarios = ["mqtt_qos0","mqtt_qos1","mqtt_qos2","coap_non","coap_con"]
rm1_labels = {"mqtt_qos0":"MQTT QoS 0","mqtt_qos1":"MQTT QoS 1","mqtt_qos2":"MQTT QoS 2","coap_non":"CoAP NON","coap_con":"CoAP CON"}

def format_mean_sd_table(df, scenarios, metric):
    out = pd.DataFrame(index=pd.Index(conditions_static, name="condition"))
    n_out = pd.DataFrame(index=out.index)
    for sc in scenarios:
        vals=[]
        ns=[]
        for cond in conditions_static:
            s = numeric(df[(df.scenario==sc) & (df.condition==cond)][metric]).dropna()
            vals.append(f"{s.mean():.2f} ± {s.std(ddof=1):.2f}" if len(s)>1 else (f"{s.mean():.2f}" if len(s)==1 else "-"))
            ns.append(int(s.count()))
        out[rm1_labels.get(sc,sc)] = vals
        n_out[rm1_labels.get(sc,sc)] = ns
    return out.reset_index(), n_out.reset_index()

for metric, fname in [
    ("pdr_pct","rm1_tabel_pdr"),
    ("latency_median","rm1_tabel_median_latency"),
    ("latency_mean","rm1_tabel_mean_latency"),
    ("latency_p95","rm1_tabel_p95_latency"),
    ("overhead_pct","rm1_tabel_overhead"),
]:
    tab,n_tab=format_mean_sd_table(char_rm,rm1_scenarios,metric)
    display(tab)
    tab.to_csv(TABLE_DIR/f"{fname}.csv",index=False)
    tab.to_markdown(TABLE_DIR/f"{fname}.md",index=False)
    n_tab.to_csv(TABLE_DIR/f"{fname}_n.csv",index=False)

# RM3 format tabel terpisah untuk tiga skenario.
rm3_scenarios=["adaptive","coap_con","mqtt_qos1"]
rm3_labels={"adaptive":"Adaptive","coap_con":"CoAP CON","mqtt_qos1":"MQTT QoS 1"}
for metric,fname in [
    ("pdr_pct","rm3_tabel_pdr"),
    ("latency_median","rm3_tabel_median_latency"),
    ("latency_mean","rm3_tabel_mean_latency"),
    ("latency_p95","rm3_tabel_p95_latency"),
    ("overhead_pct","rm3_tabel_overhead"),
]:
    tab,n_tab=format_mean_sd_table(comp_rm,rm3_scenarios,metric)
    display(tab)
    tab.to_csv(TABLE_DIR/f"{fname}.csv",index=False)
    tab.to_markdown(TABLE_DIR/f"{fname}.md",index=False)
    n_tab.to_csv(TABLE_DIR/f"{fname}_n.csv",index=False)

# Analisis kategori: unit pesan diringkas per run terlebih dahulu.
cat_run = (
    comp_msgs.assign(latency_ms=numeric(comp_msgs["latency_ms"]))
    .loc[lambda x: (numeric(x["success"])==1) & x["latency_ms"].notna()]
    .groupby(["run_id","scenario","condition","seed","category"])["latency_ms"]
    .agg(latency_median="median", latency_mean="mean", latency_p95=lambda s:s.quantile(.95))
    .reset_index()
)
cat_summary=ci_summary(cat_run,["scenario","condition","category"],["latency_median","latency_mean","latency_p95"])
display(cat_summary)
cat_summary.to_csv(TABLE_DIR/"rm_f_kategori_latensi_run.csv",index=False)
cat_summary.to_markdown(TABLE_DIR/"rm_f_kategori_latensi_run.md",index=False)

# Ringkasan tabel khusus kondisi dynamic.
dyn_summary=ci_summary(comp_rm[comp_rm.condition=="dynamic"],["scenario"],["pdr_pct","latency_median","latency_mean","latency_p95","overhead_pct"])
display(dyn_summary)
dyn_summary.to_csv(TABLE_DIR/"rm_g_dynamic_ringkasan.csv",index=False)
dyn_summary.to_markdown(TABLE_DIR/"rm_g_dynamic_ringkasan.md",index=False)
""")

md("""## 6. Sintesis, Validitas, dan Artefak

### Hasil yang boleh dinyatakan
- Hanya hasil pengamatan dan arah deskriptif antar-pasangan seed.
- Tidak ada klaim "signifikan", "terbukti", atau adaptive unggul menyeluruh.
- PDR yang sama antar skenario menunjukkan tidak ada perubahan pada hasil eksperimen, bukan kesetaraan universal.

### Batas metodologi
- Lima seed bukan lima sampel independen data PM2.5.
- Unit utama run/pasangan seed.
- Estimator loss/failure bukan packet loss aktual.
- RTT estimator berasal ACK.
- Wire bytes adalah pencatatan/model injector, bukan packet capture.
- UDP/CoAP dan TCP/MQTT dikenai perlakuan loss yang tidak identik.
- Data CAIDA tidak tersedia pada root saat audit.
- Threshold 40/60 adalah sensitivitas score, bukan eksperimen terpisah.
""")

code("""synthesis_rows=[]
for baseline in ["mqtt_qos1","coap_con"]:
    for metric in ["pdr_pct","latency_median","latency_p95","overhead_pct"]:
        sub=delta[(delta.baseline==baseline)&(delta.metric==metric)].dropna(subset=["delta_rel_pct"])
        for cond,g in sub.groupby("condition"):
            mean=g["delta_rel_pct"].mean()
            if metric=="pdr_pct":
                if mean>0: arah="adaptive lebih tinggi"
                elif mean<0: arah="adaptive lebih rendah"
                else: arah="setara"
            else:
                if mean<0: arah="adaptive lebih rendah"
                elif mean>0: arah="adaptive lebih tinggi"
                else: arah="setara"
            synthesis_rows.append({"baseline":baseline,"metric":metric,"condition":cond,"delta_mean_pct":mean,"arah":arah,"n_seed":g.seed.nunique()})
synthesis=pd.DataFrame(synthesis_rows)
display(synthesis)
synthesis.to_csv(TABLE_DIR/"rm3_sintesis_tradeoff.csv",index=False)
synthesis.to_markdown(TABLE_DIR/"rm3_sintesis_tradeoff.md",index=False)

# Ringkasan jumlah kondisi lebih baik/setara/l lebih buruk terhadap masing-masing baseline.
def arah_perbandingan(row):
    metric, mean = row["metric"], row["delta_mean_pct"]
    if abs(mean) < 1e-12:
        return "setara"
    if metric == "pdr_pct":
        return "lebih baik" if mean > 0 else "lebih buruk"
    return "lebih baik" if mean < 0 else "lebih buruk"

synthesis["arah_ringkas"] = synthesis.apply(arah_perbandingan, axis=1)
ringkasan_counts = (
    synthesis.groupby(["baseline", "metric", "arah_ringkas"])
    .size().rename("jumlah_kondisi").reset_index()
)
ringkasan_counts.to_csv(TABLE_DIR/"rm3_ringkasan_arah.csv", index=False)
ringkasan_counts.to_markdown(TABLE_DIR/"rm3_ringkasan_arah.md", index=False)

SUMMARY_DIR.mkdir(parents=True, exist_ok=True)
summary_md = (
    "# Ringkasan hasil utama Bab IV\\n\\n"
    "Ringkasan berikut bersifat deskriptif dan hanya membandingkan rata-rata Δ relatif "
    "antar-pasangan seed pada kondisi yang tersedia.\\n\\n"
    + ringkasan_counts.to_markdown(index=False)
    + "\\n\\nBatas penting: lima seed bukan lima data PM2.5 independen; "
    "hasil tidak dinyatakan signifikan secara statistik.\\n"
)
(SUMMARY_DIR / "ringkasan_hasil.md").write_text(summary_md, encoding="utf-8")
(SUMMARY_DIR / "ringkasan_hasil.txt").write_text(summary_md, encoding="utf-8")

artifact_rows=[
    ["analisis_hasil/analisis_hasil.ipynb","Notebook","RM1-RM3","Notebook final dan reproducible"],
    ["analisis_hasil/analisis_hasil_executed.ipynb","Notebook dieksekusi","RM1-RM3","Output hasil eksekusi final"],
    ["analisis_hasil/analisis_hasil_final.html","HTML","RM1-RM3","Versi HTML untuk pemeriksaan/penyusunan"],
    ["analisis_hasil/tabel/validasi_dataset.csv","Tabel","Validasi","Ringkasan kelengkapan dataset"],
    ["analisis_hasil/gambar/rm1_reliability_ack.png","Gambar","RM1.1","PDR dan ACK"],
    ["analisis_hasil/gambar/rm1_latency_median_p95.png","Gambar","RM1.2","Median/P95 latensi"],
    ["analisis_hasil/gambar/rm1_overhead.png","Gambar","RM1.3","Overhead dan byte"],
    ["analisis_hasil/gambar/rm2_decisions_category.png","Gambar","RM2.1","Keputusan berdasarkan kategori/kondisi"],
    ["analisis_hasil/gambar/rm2_dynamic_timeseries.png","Gambar","RM2.4","Time series dynamic representatif"],
    ["analisis_hasil/gambar/rm3_comparison.png","Gambar","RM3.1-RM3.3","Perbandingan tiga skenario"],
    ["analisis_hasil/gambar/rm3_delta_paired.png","Gambar","RM3.4","Delta berpasangan"],
    ["analisis_hasil/gambar/rm3_dynamic_boxplot.png","Gambar","RM3.7","Sebaran seed dynamic"],
]
art=pd.DataFrame(artifact_rows,columns=["file","jenis","bagian","tujuan"])
art.to_csv(TABLE_DIR/"daftar_artefak_final.csv",index=False)
art.to_markdown(TABLE_DIR/"daftar_artefak_final.md",index=False)

changes=pd.DataFrame([
    ["Notebook lama berisi output/analisis sangat besar","Diganti dengan notebook final ringkas berbasis RM1-RM3","Relevansi dan reproducibility"],
    ["Narasi Priority Override pada beberapa project UI lama","Narasi di Streamlit diperbaiki; notebook final tidak memakai override","Relevansi implementasi terbaru"],
    ["Grafik/tabel duplikat dari notebook lama","Hapus output dan regenerasi artefak final","Menghindari redundansi"],
    ["Threshold 40/60 tanpa eksperimen terpisah","Tidak dibuat performa fiktif; dilakukan sensitivitas score saja","Validitas metodologi"],
    ["Profil CAIDA tidak tersedia","Catat tidak dihitung, bukan dibuat dari asumsi","Tidak mengarang data"],
],columns=["Temuan","Tindakan","Alasan"])
changes.to_csv(TABLE_DIR/"daftar_analisis_dihapus.csv",index=False)
changes.to_markdown(TABLE_DIR/"daftar_analisis_dihapus.md",index=False)

added=pd.DataFrame([
    ["Validasi data terstruktur","Memudahkan audit kelengkapan"],
    ["Karakteristik PM2.5 node/kategori","Menjawab konteks RM1/RM2"],
    ["RM1 pengaruh delay/loss","Menjawab variasi jaringan"],
    ["RM2 time series dynamic","Menguji respons estimator dan keputusan"],
    ["RM2 sensitivitas threshold","Analisis skor 40/50/60 tanpa retrofit eksperimen"],
    ["RM3 delta berpasangan","Perbandingan seed yang sama"],
],columns=["Analisis baru","Tujuan"])
added.to_csv(TABLE_DIR/"daftar_analisis_baru.csv",index=False)
added.to_markdown(TABLE_DIR/"daftar_analisis_baru.md",index=False)

display(art); display(changes); display(added)

# Ekspor seluruh tabel CSV yang dihasilkan notebook ke satu workbook Excel.
csv_files = sorted(TABLE_DIR.glob("*.csv"))
if csv_files:
    excel_path = PROJECT / "bab4_final_output" / "bab4_final_tabel.xlsx"
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        used_names = set()
        for csv_path in csv_files:
            sheet = csv_path.stem[:31]
            base = sheet
            i = 1
            while sheet in used_names:
                suffix = f"_{i}"
                sheet = base[:31-len(suffix)] + suffix
                i += 1
            used_names.add(sheet)
            pd.read_csv(csv_path).to_excel(writer, sheet_name=sheet, index=False)
    print("Workbook:", excel_path)
print("Notebook final selesai dieksekusi.")
""")

source = root / "bab4_final.ipynb"
nbf.write(nb, source)
print("Wrote", source)
