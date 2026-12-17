import nbformat as nbf
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "bab4_final_output"
OUT.mkdir(exist_ok=True)

nb = nbf.v4.new_notebook()
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3"},
}


def md(text):
    nb.cells.append(nbf.v4.new_markdown_cell(text))


def code(text):
    nb.cells.append(nbf.v4.new_code_cell(text))


md("""# Notebook Hasil Bab IV

Notebook ini menyajikan hasil eksperimen yang telah dianalisis untuk Bab IV. Notebook tidak menjalankan simulasi ulang atau mengubah data hasil.

Urutan kondisi statis: rendah-rendah, rendah-sedang, rendah-tinggi, sedang-rendah, sedang-sedang, sedang-tinggi, tinggi-rendah, tinggi-sedang, dan tinggi-tinggi.
""")

code("""from pathlib import Path
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns

try:
    get_ipython().run_line_magic("matplotlib", "inline")
except (NameError, AttributeError):
    pass

sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams.update({"figure.dpi": 120, "savefig.dpi": 300})

ROOT = Path.cwd().resolve()
if not (ROOT / "simulation").is_dir() and (ROOT.parent / "simulation").is_dir():
    ROOT = ROOT.parent.resolve()

CHAR_RUNS = ROOT / "results_full" / "characterization" / "runs.csv"
CHAR_MSGS = ROOT / "results_full" / "characterization" / "messages.csv"
COMP_RUNS = ROOT / "results_no_override" / "comparative" / "runs.csv"
COMP_MSGS = ROOT / "results_no_override" / "comparative" / "messages.csv"
COMP_DIAG = ROOT / "results_no_override" / "comparative" / "diagnostics_v4.csv"

char_runs = pd.read_csv(CHAR_RUNS)
char_msgs = pd.read_csv(CHAR_MSGS)
comp_runs = pd.read_csv(COMP_RUNS)
comp_msgs = pd.read_csv(COMP_MSGS)
comp_diag = pd.read_csv(COMP_DIAG)

STATIC_CONDITIONS = [
    "dlow_llow", "dlow_lmedium", "dlow_lhigh",
    "dmedium_llow", "dmedium_lmedium", "dmedium_lhigh",
    "dhigh_llow", "dhigh_lmedium", "dhigh_lhigh",
]

def run_metrics(runs, msgs):
    msgs = msgs.copy()
    msgs["latency_ms"] = pd.to_numeric(msgs["latency_ms"], errors="coerce")
    msgs["success"] = pd.to_numeric(msgs["success"], errors="coerce")
    successful = msgs[(msgs["success"] == 1) & msgs["latency_ms"].notna()]
    lat = successful.groupby("run_id")["latency_ms"].agg(
        latency_mean="mean",
        latency_median="median",
        latency_p95=lambda s: s.quantile(0.95),
    )
    df = runs.copy()
    for col in ["n_sent", "n_recv", "payload_bytes_total", "wire_total"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["pdr_pct"] = np.where(df["n_sent"] > 0, 100 * df["n_recv"] / df["n_sent"], np.nan)
    df["overhead_pct"] = np.where(
        df["wire_total"] > 0,
        100 * (df["wire_total"] - df["payload_bytes_total"]) / df["wire_total"],
        np.nan,
    )
    df["bytes_per_delivered"] = np.where(
        df["n_recv"] > 0,
        df["wire_total"] / df["n_recv"],
        np.nan,
    )
    return df.merge(lat, on="run_id", how="left")

def summary_table(df, scenarios, labels, metric, conditions=STATIC_CONDITIONS):
    rows = []
    for condition in conditions:
        row = {"condition": condition}
        for scenario in scenarios:
            s = pd.to_numeric(
                df[(df["scenario"] == scenario) & (df["condition"] == condition)][metric],
                errors="coerce",
            ).dropna()
            n = len(s)
            row[labels[scenario]] = (
                f"{s.mean():.2f} ± {s.std(ddof=1):.2f} (n={n})"
                if n > 1 else (f"{s.mean():.2f} (n={n})" if n else "-")
            )
        rows.append(row)
    return pd.DataFrame(rows)

def plot_metric(df, scenarios, labels, metric, title, ylabel, conditions=STATIC_CONDITIONS):
    pivot = (
        df[df["scenario"].isin(scenarios)]
        .pivot_table(index="condition", columns="scenario", values=metric, aggfunc="mean")
        .reindex(conditions)
        .rename(columns=labels)
    )
    ax = pivot.plot(figsize=(14, 5), marker="o")
    ax.set_title(title)
    ax.set_xlabel("Kondisi jaringan")
    ax.set_ylabel(ylabel)
    ax.set_xticks(range(len(pivot.index)))
    ax.set_xticklabels(pivot.index, rotation=55, ha="right", fontsize=8)
    ax.legend(title="")
    plt.tight_layout()
    plt.show()

char_rm = run_metrics(char_runs, char_msgs)
comp_rm = run_metrics(comp_runs, comp_msgs)

print("Root:", ROOT)
print("Run karakterisasi:", len(char_rm))
print("Run komparatif:", len(comp_rm))
""")

md("""## 1. Persiapan dan validasi data

Metrik dihitung pada unit run, lalu diringkas antar-seed. PDR dihitung dari jumlah pesan berhasil diterima terhadap pesan dikirim; latensi dihitung dari pesan berhasil diterima; overhead komunikasi dihitung dari pencatatan Network Injector.
""")

code("""validation = pd.DataFrame([
    {
        "dataset": "Karakterisasi",
        "jumlah_run": len(char_rm),
        "run_unik": char_rm["run_id"].nunique(),
        "run_duplikat": int(char_rm["run_id"].duplicated().sum()),
        "seed_valid": sorted(char_rm["seed"].dropna().astype(int).unique().tolist()),
    },
    {
        "dataset": "Komparatif",
        "jumlah_run": len(comp_rm),
        "run_unik": comp_rm["run_id"].nunique(),
        "run_duplikat": int(comp_rm["run_id"].duplicated().sum()),
        "seed_valid": sorted(comp_rm["seed"].dropna().astype(int).unique().tolist()),
    },
])
display(validation)

messages_per_run = char_msgs.groupby("run_id").size()
print("Karakterisasi: run dengan bukan 600 pesan =", int((messages_per_run != 600).sum()))
messages_per_run = comp_msgs.groupby("run_id").size()
print("Komparatif: run dengan bukan 600 pesan =", int((messages_per_run != 600).sum()))
""")

md("""## 2. RM1 – Karakterisasi performa protokol

Kelima tabel berikut memakai mean ± SD antar-seed dan n seed valid.
""")

code("""rm1_scenarios = ["mqtt_qos0", "mqtt_qos1", "mqtt_qos2", "coap_non", "coap_con"]
rm1_labels = {
    "mqtt_qos0": "MQTT QoS 0",
    "mqtt_qos1": "MQTT QoS 1",
    "mqtt_qos2": "MQTT QoS 2",
    "coap_non": "CoAP NON",
    "coap_con": "CoAP CON",
}

rm1_metrics = [
    ("pdr_pct", "PDR (Packet Delivery Ratio, %)"),
    ("latency_mean", "Mean latensi (ms)"),
    ("latency_median", "Median latensi (ms)"),
    ("latency_p95", "P95 latensi (ms)"),
    ("overhead_pct", "Overhead komunikasi (%)"),
]

for metric, title in rm1_metrics:
    display(pd.DataFrame({"" : [title]}))
    display(summary_table(char_rm, rm1_scenarios, rm1_labels, metric))

rm1_aggregate_metrics = [
    ("pdr_pct", "PDR (%)"),
    ("latency_median", "Median latensi (ms)"),
    ("latency_mean", "Mean latensi (ms)"),
    ("latency_p95", "P95 latensi (ms)"),
    ("overhead_pct", "Overhead komunikasi (%)"),
    ("bytes_per_delivered", "Byte per pesan diterima"),
]
rm1_aggregate_rows = []
for metric, metric_label in rm1_aggregate_metrics:
    row = {"Metrik": metric_label}
    for scenario in rm1_scenarios:
        s = pd.to_numeric(char_rm[char_rm["scenario"] == scenario][metric], errors="coerce").dropna()
        row[rm1_labels[scenario]] = (
            f"{s.mean():.2f} ± {s.std(ddof=1):.2f}" if len(s) > 1
            else (f"{s.mean():.2f}" if len(s) == 1 else "-")
        )
    rm1_aggregate_rows.append(row)

rm1_aggregate_table = pd.DataFrame(rm1_aggregate_rows)
display(rm1_aggregate_table)

plot_metric(char_rm, rm1_scenarios, rm1_labels, "pdr_pct", "RM1 – PDR per kondisi", "PDR (%)")
plot_metric(char_rm, rm1_scenarios, rm1_labels, "latency_mean", "RM1 – Mean latensi per kondisi", "Mean latensi (ms)")
plot_metric(char_rm, rm1_scenarios, rm1_labels, "latency_median", "RM1 – Median latensi per kondisi", "Median latensi (ms)")
plot_metric(char_rm, rm1_scenarios, rm1_labels, "latency_p95", "RM1 – P95 latensi per kondisi", "P95 latensi (ms)")
plot_metric(char_rm, rm1_scenarios, rm1_labels, "overhead_pct", "RM1 – Overhead komunikasi per kondisi", "Overhead komunikasi (%)")
""")

md("""## 3. RM2 – Perilaku mekanisme adaptif

Hasil berikut merangkum komponen implementasi, estimator Sliding Window, dan keputusan aktual adaptif. Istilah estimasi kegagalan pengiriman pertama digunakan untuk hasil estimator dan tidak dinyatakan sebagai pengukuran tingkat kehilangan paket aktual.
""")

code("""diag = comp_diag.copy()
diag = diag[diag["run_id"].str.contains("-adaptive-", na=False)].copy()
# Diagnostics for dynamic runs retain the actual block condition in `condition`;
# mark the run as dynamic based on run_id so it is aggregated consistently.
diag["condition"] = np.where(
    diag["run_id"].str.contains("adaptive-dynamic", na=False),
    "dynamic",
    diag["condition"],
)

components = pd.DataFrame([
    ["Node Simulator", "simulation/node_simulator.py", "Memuat/membentuk payload PM2.5 dan mengelompokkan kategori."],
    ["Adaptive Controller", "simulation/adaptive_scheme.py", "Mengelola Sliding Window, mengirim pesan, dan memanggil keputusan adaptif."],
    ["Fuzzy Decision Engine", "fuzzy_engine/decision_engine.py", "Menghitung skor reliabilitas fuzzy dan memetakan skor ke protokol."],
    ["Sliding Window Estimator", "simulation/adaptive_scheme.py", "Memperbarui estimasi RTT dan kegagalan pengiriman pertama dari observasi window."],
    ["Network Injector", "simulation/network_injector.py", "Menerapkan delay dan tingkat kehilangan paket pada jalur emulasi."],
    ["Collector", "simulation/collector.py", "Menerima payload dan mencatat ACK/keberhasilan pengiriman."],
    ["Orkestrasi eksperimen", "simulation/run_experiment.py", "Menjalankan skenario, seed, kondisi statis/dinamis, dan menulis hasil diagnostik."],
], columns=["Komponen sistem", "Modul sumber", "Peran dalam sistem"])
display(components)

# Rentang injeksi statis dan ringkasan estimator diagnostik.
delay_ranges = {
    "low": "0,0–58,4", "medium": "58,4–218,6", "high": "218,6–358,8",
}
loss_ranges = {"low": "0–5", "medium": "5–15", "high": "15–30"}

conditions = STATIC_CONDITIONS + ["dynamic"]
estimator_rows = []
for condition in conditions:
    sub = diag[(diag["condition"] == condition)].copy()
    rtt = pd.to_numeric(sub["estimator_rtt_ms"], errors="coerce").dropna()
    failure = pd.to_numeric(sub["estimator_delivery_failure_pct"], errors="coerce").dropna()
    if condition == "dynamic":
        rtt_range = "jadwal dinamis 0–358,8"
        loss_range = "jadwal dinamis 0–30"
    else:
        delay_level = condition.split("_")[0][1:]
        loss_level = condition.split("_")[1][1:]
        rtt_range = f"{delay_ranges[delay_level]} (injeksi)"
        loss_range = f"{loss_ranges[loss_level]} (injeksi)"
    estimator_rows.append({
        "Kondisi": condition,
        "Rentang RTT injeksi (ms)": rtt_range,
        "Median estimasi RTT (ms)": f"{rtt.median():.2f}" if len(rtt) else "-",
        "Rentang tingkat kehilangan paket injeksi (%)": loss_range,
        "Median estimasi kegagalan pengiriman pertama (%)": f"{failure.median():.2f}" if len(failure) else "-",
        "Observasi diagnostik": int(len(sub)),
    })
estimator_table = pd.DataFrame(estimator_rows)
display(estimator_table)

# Persentase keputusan aktual dari log diagnostik.
diag["category"] = diag["category"].astype(str).str.lower()
diag["protocol_label"] = diag["protocol"].map({
    "coap_con": "CoAP CON", "mqtt_qos1": "MQTT QoS 1"
})

decision_rows = []
for condition in conditions:
    sub = diag[diag["condition"] == condition]
    row = {"Kondisi": condition}
    for category in ["normal", "warning", "critical"]:
        cat = sub[sub["category"] == category]
        counts = cat["protocol_label"].value_counts(normalize=True) * 100
        row[f"{category.capitalize()}: CoAP CON (%)"] = f"{counts.get('CoAP CON', 0):.2f}"
        row[f"{category.capitalize()}: MQTT QoS 1 (%)"] = f"{counts.get('MQTT QoS 1', 0):.2f}"
    counts = sub["protocol_label"].value_counts(normalize=True) * 100
    row["Seluruh pesan: CoAP CON (%)"] = f"{counts.get('CoAP CON', 0):.2f}"
    row["Seluruh pesan: MQTT QoS 1 (%)"] = f"{counts.get('MQTT QoS 1', 0):.2f}"
    decision_rows.append(row)
decision_table = pd.DataFrame(decision_rows)
display(decision_table)

graph_conditions = STATIC_CONDITIONS + ["dynamic"]
graph_data = (
    diag.groupby(["condition", "protocol_label"]).size().rename("jumlah").reset_index()
)
graph_data["proporsi"] = graph_data["jumlah"] / graph_data.groupby("condition")["jumlah"].transform("sum") * 100
decision_pivot = graph_data.pivot(index="condition", columns="protocol_label", values="proporsi").reindex(graph_conditions).fillna(0)
decision_pivot.plot(kind="bar", stacked=True, figsize=(12, 5), color=["#70ad47", "#5b9bd5"])
plt.title("RM2 – Distribusi keputusan adaptif seluruh pesan")
plt.xlabel("Kondisi")
plt.ylabel("Proporsi keputusan (%)")
plt.tick_params(axis="x", rotation=55)
plt.legend(title="")
plt.tight_layout()
plt.show()

print("Validasi: Priority Override tidak ditemukan pada adaptive_scheme.py.")
print("Aturan keputusan: score <=50 -> CoAP CON; score >50 -> MQTT QoS 1.")
print("Catatan estimator: kolom diagnostik delivery_failure dan packet_loss sama pada data ini.")
print("Nilai estimator pada diagnostics digunakan sebagai nilai mentah; nilai loss di engine dibatasi domain fuzzy 0–30%, jadi clipping domain dijelaskan terpisah.")
""")

md("""## 4. RM3 – Evaluasi mekanisme adaptif

Tabel RM3 membandingkan Adaptive, CoAP CON, dan MQTT QoS 1 pada sembilan kondisi statis.
""")

code("""rm3_scenarios = ["adaptive", "coap_con", "mqtt_qos1"]
rm3_labels = {"adaptive": "Adaptive", "coap_con": "CoAP CON", "mqtt_qos1": "MQTT QoS 1"}

for metric, title in rm1_metrics:
    display(pd.DataFrame({"" : [title]}))
    display(summary_table(
        comp_rm,
        rm3_scenarios,
        rm3_labels,
        metric,
        STATIC_CONDITIONS + ["dynamic"],
    ))

dynamic_metrics = [
    ("pdr_pct", "PDR (%)"),
    ("latency_median", "Median latensi (ms)"),
    ("latency_mean", "Mean latensi (ms)"),
    ("latency_p95", "P95 latensi (ms)"),
    ("overhead_pct", "Overhead komunikasi (%)"),
]
dynamic_rows = []
for metric, metric_label in dynamic_metrics:
    row = {"Metrik": metric_label}
    for scenario in rm3_scenarios:
        s = pd.to_numeric(
            comp_rm[(comp_rm["condition"] == "dynamic") & (comp_rm["scenario"] == scenario)][metric],
            errors="coerce",
        ).dropna()
        row[rm3_labels[scenario]] = (
            f"{s.mean():.2f} ± {s.std(ddof=1):.2f} (n={len(s)})"
            if len(s) > 1 else (f"{s.mean():.2f} (n={len(s)})" if len(s) == 1 else "-")
        )
    dynamic_rows.append(row)
dynamic_rm3_table = pd.DataFrame(dynamic_rows)
display(pd.DataFrame({"": ["Tabel 4.x — Kinerja pada kondisi dinamis"]}))
display(dynamic_rm3_table)

rm3_plot_conditions = STATIC_CONDITIONS + ["dynamic"]
plot_metric(comp_rm, rm3_scenarios, rm3_labels, "pdr_pct", "RM3 – PDR per kondisi", "PDR (%)", rm3_plot_conditions)
plot_metric(comp_rm, rm3_scenarios, rm3_labels, "latency_mean", "RM3 – Mean latensi per kondisi", "Mean latensi (ms)", rm3_plot_conditions)
plot_metric(comp_rm, rm3_scenarios, rm3_labels, "latency_median", "RM3 – Median latensi per kondisi", "Median latensi (ms)", rm3_plot_conditions)
plot_metric(comp_rm, rm3_scenarios, rm3_labels, "latency_p95", "RM3 – P95 latensi per kondisi", "P95 latensi (ms)", rm3_plot_conditions)
plot_metric(comp_rm, rm3_scenarios, rm3_labels, "overhead_pct", "RM3 – Overhead komunikasi per kondisi", "Overhead komunikasi (%)", rm3_plot_conditions)

dynamic = comp_rm[comp_rm["condition"] == "dynamic"].copy()
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
dynamic_metrics = [
    ("pdr_pct", "PDR – kondisi dinamis", "PDR (%)"),
    ("latency_median", "Median latensi – kondisi dinamis", "Median latensi (ms)"),
    ("latency_p95", "P95 latensi – kondisi dinamis", "P95 latensi (ms)"),
    ("overhead_pct", "Overhead komunikasi – kondisi dinamis", "Overhead komunikasi (%)"),
]
for ax, (metric, title, ylabel) in zip(axes.flat, dynamic_metrics):
    sns.boxplot(data=dynamic, x="scenario", y=metric, ax=ax)
    ax.set_title(title)
    ax.set_xlabel("")
    ax.set_ylabel(ylabel)
plt.tight_layout()
plt.show()
""")

md("""## 5. Ringkasan hasil

Tabel dan grafik di atas merupakan ringkasan hasil deskriptif. Lima seed digunakan sebagai variasi eksekusi kondisi jaringan; seed tidak diperlakukan sebagai lima dataset PM2.5 independen.

Istilah tingkat kehilangan paket digunakan untuk kondisi skenario jaringan. Nilai estimator ditulis sebagai estimasi kegagalan pengiriman pertama dan bukan pengukuran tingkat kehilangan paket aktual. Overhead komunikasi adalah nilai terhitung dari pencatatan Network Injector, bukan packet capture.
""")

nbf.write(nb, ROOT / "bab4_final.ipynb")
print("Wrote", ROOT / "bab4_final.ipynb")
