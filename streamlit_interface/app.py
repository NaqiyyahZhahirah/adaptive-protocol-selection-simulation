from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
RESULT_ROOTS = [ROOT / name for name in ("results", "results1", "results2", "results3")]
PALETTE = {"adaptive": "#c9f31d", "mqtt_qos1": "#5e8bff", "coap_con": "#ff9c68"}
SCENARIO_LABELS = {"adaptive": "Adaptif", "mqtt_qos1": "MQTT QoS 1", "coap_con": "CoAP CON"}
CHAR_LABELS = {"mqtt_qos0": "MQTT QoS 0", "mqtt_qos1": "MQTT QoS 1", "mqtt_qos2": "MQTT QoS 2", "coap_non": "CoAP NON", "coap_con": "CoAP CON"}
CATEGORY_ORDER = ["normal", "warning", "critical"]

st.set_page_config(page_title="AeroLink · Hasil Simulasi", page_icon="◈", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --bg:#101311; --panel:#171b18; --line:#2a302b; --muted:#a0a89f; --lime:#c9f31d; --white:#f4f5ef; }
.stApp { background:var(--bg); color:var(--white); font-family:'Manrope',sans-serif; }
[data-testid="stSidebar"] { background:#151916; border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { font-family:'Manrope',sans-serif; }
.hero { padding:24px 0 12px; }
.eyebrow { color:var(--lime); font:500 11px 'DM Mono',monospace; letter-spacing:.16em; text-transform:uppercase; }
.hero h1 { font-size:clamp(36px,5vw,62px); line-height:1.03; letter-spacing:-.055em; margin:16px 0 14px; }
.hero h1 span { color:var(--lime); }
.hero p { color:var(--muted); font-size:15px; max-width:700px; line-height:1.75; }
.section-kicker { color:var(--lime); font:500 10px 'DM Mono',monospace; letter-spacing:.16em; text-transform:uppercase; margin:22px 0 7px; }
.note { background:#171c18; border:1px solid var(--line); border-left:3px solid var(--lime); padding:15px 18px; border-radius:8px; color:#cbd0c8; line-height:1.7; font-size:13px; }
.small-muted { color:var(--muted); font-size:12px; }
h2,h3 { letter-spacing:-.035em; }
div[data-testid="stMetric"] { background:#171b18; border:1px solid var(--line); padding:16px 18px; border-radius:10px; }
div[data-testid="stMetricLabel"] { color:var(--muted); }
div[data-testid="stMetricValue"] { font-family:'DM Mono',monospace; }
.stTabs [data-baseweb="tab-list"] { gap:24px; border-bottom:1px solid var(--line); }
.stTabs [data-baseweb="tab"] { color:var(--muted); }
</style>
""", unsafe_allow_html=True)


def find_result_dirs():
    found = []
    for root in RESULT_ROOTS:
        for sub in ("comparative", "comparative1"):
            d = root / sub
            if (d / "runs.csv").is_file() and (d / "messages.csv").is_file():
                found.append(d)
    return found


def find_characterization_dirs():
    found = []
    for root in RESULT_ROOTS:
        d = root / "characterization"
        if (d / "runs.csv").is_file() and (d / "messages.csv").is_file():
            found.append(d)
    return found


@st.cache_data(show_spinner=False)
def load_csv(path, mtime):
    return pd.read_csv(path)


def pretty_condition(value):
    if value == "dynamic":
        return "Dinamis · berubah setiap 60 pesan"
    pieces = value.split("_")
    names = {"low": "Rendah", "medium": "Sedang", "high": "Tinggi"}
    if len(pieces) == 2:
        return f"Delay {names.get(pieces[0][1:], pieces[0])} · Loss {names.get(pieces[1][1:], pieces[1])}"
    return value


def build_metrics(messages, runs):
    m = messages.copy()
    for col in ("latency_ms", "success", "payload_bytes"):
        if col in m:
            m[col] = pd.to_numeric(m[col], errors="coerce")
    r = runs.copy()
    for col in ("n_sent", "n_recv", "wire_total", "payload_bytes_total", "duration_s"):
        if col in r:
            r[col] = pd.to_numeric(r[col], errors="coerce")
    lat = m.groupby("run_id").latency_ms.agg(median_ms="median", mean_ms="mean", p95_ms=lambda s: s.quantile(.95))
    out = r.set_index("run_id").join(lat).reset_index()
    out["pdr_pct"] = 100 * out.n_recv / out.n_sent.replace(0, pd.NA)
    out["overhead_pct"] = 100 * (out.wire_total - out.payload_bytes_total) / out.wire_total.replace(0, pd.NA)
    out["bytes_delivered"] = out.wire_total / out.n_recv.replace(0, pd.NA)
    return m, out


st.sidebar.markdown("<div class='eyebrow'>Filter</div>", unsafe_allow_html=True)
st.sidebar.title("Navigasi data")
result_dirs = find_result_dirs()
char_dirs = find_characterization_dirs()
if not result_dirs:
    st.error("File hasil comparative belum ditemukan. Pastikan `runs.csv` dan `messages.csv` tersedia di salah satu folder results/comparative.")
    st.stop()
labels = [str(d.relative_to(ROOT)).replace("\\", "/") for d in result_dirs]
default = labels.index("results/comparative") if "results/comparative" in labels else 0
selected = st.sidebar.selectbox("Dataset hasil", labels, index=default)
result_dir = ROOT / selected
runs_path, msgs_path = result_dir / "runs.csv", result_dir / "messages.csv"
runs_raw = load_csv(str(runs_path), runs_path.stat().st_mtime)
messages_raw = load_csv(str(msgs_path), msgs_path.stat().st_mtime)
messages_raw, metrics = build_metrics(messages_raw, runs_raw)

if char_dirs:
    char_labels = [str(d.relative_to(ROOT)).replace("\\", "/") for d in char_dirs]
    default_char = char_labels.index("results/characterization") if "results/characterization" in char_labels else 0
    char_choice = st.sidebar.selectbox("Dataset karakterisasi (Bab 4.2)", char_labels, index=default_char)
    char_dir = ROOT / char_choice
    char_runs_raw = load_csv(str(char_dir / "runs.csv"), (char_dir / "runs.csv").stat().st_mtime)
    char_msgs_raw = load_csv(str(char_dir / "messages.csv"), (char_dir / "messages.csv").stat().st_mtime)
    char_messages, char_metrics = build_metrics(char_msgs_raw, char_runs_raw)
    char_messages["acked"] = pd.to_numeric(char_messages.get("acked", 0), errors="coerce")
    char_metrics["ack_pct"] = char_messages.groupby("run_id").acked.mean().mul(100).reindex(char_metrics.run_id).to_numpy()
else:
    char_choice, char_messages, char_metrics = None, pd.DataFrame(), pd.DataFrame()

conditions = sorted(metrics.condition.dropna().unique(), key=lambda x: (x == "dynamic", x))
condition_options = ["Semua kondisi"] + conditions
chosen_condition = st.sidebar.selectbox("Kondisi jaringan", condition_options, format_func=lambda x: "Semua kondisi" if x == "Semua kondisi" else pretty_condition(x))
if "seed" in metrics:
    seeds = sorted(pd.to_numeric(metrics.seed, errors="coerce").dropna().astype(int).unique())
    chosen_seeds = st.sidebar.multiselect("Seed eksperimen", seeds, default=seeds)
else:
    chosen_seeds = []
filtered = metrics.copy()
if chosen_condition != "Semua kondisi":
    filtered = filtered[filtered.condition == chosen_condition]
if chosen_seeds and "seed" in filtered:
    filtered = filtered[pd.to_numeric(filtered.seed, errors="coerce").isin(chosen_seeds)]
if filtered.empty:
    st.warning("Tidak ada run untuk filter yang dipilih.")
    st.stop()
msg_filtered = messages_raw[messages_raw.run_id.isin(filtered.run_id)]

st.markdown("""
<div class="hero">
 <div class="eyebrow">Protokol adaptif · IoT · PM2.5</div>
 <h1>Simulasi Protokol Adaptif.</span></h1>
 <p>Dashboard hasil simulasi pemilihan protokol MQTT atau CoAP untuk telemetri kualitas udara. Bandingkan kinerja pengiriman, pahami keputusan sistem, dan telusuri perjalanan data dari sumber hingga penerima.</p>
</div>
""", unsafe_allow_html=True)
st.markdown(f"<div class='small-muted'>SUMBER HASIL &nbsp; / &nbsp; {selected} &nbsp; · &nbsp; {len(filtered):,} run ditampilkan</div>", unsafe_allow_html=True)

tab_results, tab_char, tab_method, tab_data = st.tabs(["01  Evaluasi adaptif", "02  Karakterisasi protokol", "03  Pipeline & implementasi", "04  Data & metodologi"])

with tab_results:
    adaptive = filtered[filtered.scenario == "adaptive"]
    total_sent = int(filtered.n_sent.sum())
    mean_pdr = adaptive.pdr_pct.mean() if not adaptive.empty else filtered.pdr_pct.mean()
    mean_latency = adaptive.median_ms.mean() if not adaptive.empty else filtered.median_ms.mean()
    mean_overhead = adaptive.overhead_pct.mean() if not adaptive.empty else filtered.overhead_pct.mean()
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Pesan diuji", f"{total_sent:,}", help="Jumlah pesan dari seluruh run yang tampil.")
    k2.metric("PDR adaptif", f"{mean_pdr:.1f}%" if pd.notna(mean_pdr) else "—", help="Rasio pesan yang diterima terhadap pesan dikirim.")
    k3.metric("Median latensi", f"{mean_latency:.1f} ms" if pd.notna(mean_latency) else "—")
    k4.metric("Overhead jaringan", f"{mean_overhead:.1f}%" if pd.notna(mean_overhead) else "—")
    st.markdown("<div class='section-kicker'>01 / Perbandingan kinerja</div>", unsafe_allow_html=True)
    st.subheader("Seberapa baik tiap skema mengirim pesan?")
    st.caption("Nilai adalah rerata antar-run yang lolos filter; setiap seed diperlakukan sebagai satu pengulangan eksperimen.")
    summary = filtered.groupby("scenario", as_index=False).agg(PDR=("pdr_pct", "mean"), **{"Latensi median (ms)": ("median_ms", "mean"), "Overhead (%)": ("overhead_pct", "mean"), "Byte per pesan diterima": ("bytes_delivered", "mean")})
    order = [s for s in ("adaptive", "mqtt_qos1", "coap_con") if s in summary.scenario.values]
    summary["scenario"] = pd.Categorical(summary.scenario, categories=order, ordered=True)
    summary = summary.sort_values("scenario").set_index("scenario").rename(index=SCENARIO_LABELS)
    left, right = st.columns(2)
    with left:
        st.markdown("**Packet delivery ratio**")
        st.bar_chart(summary[["PDR"]], color=PALETTE["adaptive"])
    with right:
        st.markdown("**Latensi median**")
        st.bar_chart(summary[["Latensi median (ms)"]], color=PALETTE["mqtt_qos1"])
    st.markdown("<div class='section-kicker'>02 / Ketahanan kondisi jaringan</div>", unsafe_allow_html=True)
    condition_chart = filtered.groupby(["condition", "scenario"], as_index=False).agg(PDR=("pdr_pct", "mean"), Latensi=("median_ms", "mean"))
    condition_chart["Kondisi"] = condition_chart.condition.map(pretty_condition)
    if chosen_condition == "Semua kondisi":
        chart = condition_chart.pivot(index="Kondisi", columns="scenario", values="PDR")
        chart = chart.rename(columns=SCENARIO_LABELS)
        st.markdown("**PDR menurut kondisi jaringan**")
        st.line_chart(chart, color=[PALETTE[s] for s in order])
    else:
        st.info(f"Filter aktif: **{pretty_condition(chosen_condition)}**. Pilih *Semua kondisi* untuk melihat kurva seluruh kondisi.")
    st.markdown("<div class='section-kicker'>03 / Pilihan protokol adaptif</div>", unsafe_allow_html=True)
    adaptive_msgs = msg_filtered[msg_filtered.scenario == "adaptive"]
    if not adaptive_msgs.empty and {"category", "protocol"}.issubset(adaptive_msgs.columns):
        shares = pd.crosstab(adaptive_msgs.category, adaptive_msgs.protocol, normalize="index").reindex(CATEGORY_ORDER).fillna(0) * 100
        shares.index = ["Normal", "Peringatan", "Kritis"]
        st.markdown("**Proporsi keputusan protokol pada tiap kategori PM2.5**")
        st.bar_chart(shares, color=["#c9f31d", "#5e8bff"])
        st.caption("Semua kategori diputuskan oleh Fuzzy Decision Engine berdasarkan skor fuzzy; threshold utama adalah 50.")
    else:
        st.info("Kolom kategori/protokol adaptif tidak tersedia pada dataset ini.")
    with st.expander("Lihat tabel ringkasan run"):
        show_cols = [c for c in ("scenario", "condition", "seed", "n_sent", "n_recv", "pdr_pct", "median_ms", "p95_ms", "overhead_pct", "duration_s") if c in filtered]
        st.dataframe(filtered[show_cols].rename(columns={"scenario": "Skema", "condition": "Kondisi", "seed": "Seed", "n_sent": "Dikirim", "n_recv": "Diterima", "pdr_pct": "PDR (%)", "median_ms": "Median (ms)", "p95_ms": "P95 (ms)", "overhead_pct": "Overhead (%)", "duration_s": "Durasi (s)"}), use_container_width=True, hide_index=True)
    if not adaptive.empty:
        best = adaptive.groupby("condition").pdr_pct.mean().idxmax()
        st.markdown(f"<div class='note'><b>Cara membaca:</b> PDR lebih tinggi berarti lebih banyak pesan sampai ke collector. Latensi dihitung dari waktu kirim hingga penerimaan pertama yang tercatat. Pada hasil terpilih, PDR adaptif tertinggi tercatat pada <b>{pretty_condition(best)}</b>; lihat grafik dan tabel di atas untuk membandingkan protokol serta seed.</div>", unsafe_allow_html=True)

with tab_char:
    st.markdown("<div class='section-kicker'>Bab 4.2 · benchmark protokol tetap</div>", unsafe_allow_html=True)
    st.header("Karakteristik kinerja tiap protokol")
    st.markdown("Lima konfigurasi protokol diuji pada sembilan kombinasi jaringan statis. Bagian ini mengikuti notebook Bab 4: membandingkan reliability operasional (PDR), ACK protokol, latency, dan protocol overhead. Data diambil dari run karakterisasi, terpisah dari evaluasi komparatif adaptif.")
    if char_metrics.empty:
        st.warning("File hasil karakterisasi belum ditemukan pada results*/characterization.")
    else:
        char_conditions = sorted(char_metrics.condition.dropna().unique())
        char_filter = st.selectbox("Kondisi karakterisasi", ["Semua kondisi"] + char_conditions, format_func=lambda x: x if x == "Semua kondisi" else pretty_condition(x), key="char_condition")
        cm = char_metrics.copy()
        if char_filter != "Semua kondisi":
            cm = cm[cm.condition == char_filter]
        char_summary = cm.groupby("scenario", as_index=False).agg(
            PDR_pct=("pdr_pct", "mean"), ACK_pct=("ack_pct", "mean"),
            Median_ms=("median_ms", "mean"), Mean_ms=("mean_ms", "mean"),
            P95_ms=("p95_ms", "mean"), Overhead_pct=("overhead_pct", "mean"),
            Byte_per_delivered=("bytes_delivered", "mean"), jumlah_run=("run_id", "count"),
        )
        char_order = [s for s in CHAR_LABELS if s in char_summary.scenario.values]
        char_summary["scenario"] = pd.Categorical(char_summary.scenario, char_order, ordered=True)
        char_summary = char_summary.sort_values("scenario").set_index("scenario")
        char_summary.index = char_summary.index.map(CHAR_LABELS)
        st.caption(f"Sumber: `{char_choice}` · ringkasan rerata per run. PDR berasal dari penerimaan payload collector; ACK adalah status ACK protokol.")
        a,b,c,d = st.columns(4)
        best_pdr = char_summary.PDR_pct.idxmax()
        best_latency = char_summary.Median_ms.idxmin()
        best_overhead = char_summary.Overhead_pct.idxmin()
        a.metric("PDR tertinggi", best_pdr, f"{char_summary.loc[best_pdr, 'PDR_pct']:.2f}%")
        b.metric("Median latency terendah", best_latency, f"{char_summary.loc[best_latency, 'Median_ms']:.2f} ms")
        c.metric("Overhead terendah", best_overhead, f"{char_summary.loc[best_overhead, 'Overhead_pct']:.2f}%")
        d.metric("Jumlah run", f"{int(char_summary.jumlah_run.sum()):,}")
        st.markdown("<div class='section-kicker'>4.2.1 · reliability</div>", unsafe_allow_html=True)
        l,r = st.columns(2)
        with l:
            st.markdown("**PDR: pesan diterima collector / pesan dikirim**")
            st.bar_chart(char_summary[["PDR_pct"]], color="#c9f31d")
        with r:
            st.markdown("**ACK protokol**")
            st.bar_chart(char_summary[["ACK_pct"]], color="#5e8bff")
        st.caption("PDR dan ACK tidak identik: PDR mengukur payload yang sampai ke collector; ACK mengukur protokol mengonfirmasi pertukaran.")
        st.markdown("<div class='section-kicker'>4.2.2 · latency</div>", unsafe_allow_html=True)
        st.markdown("Per run, latency dihitung hanya untuk pesan dengan penerimaan dan timestamp tercatat. Bar berikut adalah rerata dari statistik run-level.")
        st.bar_chart(char_summary[["Median_ms", "Mean_ms", "P95_ms"]], color=["#c9f31d", "#5e8bff", "#ff9c68"])
        st.markdown("<div class='section-kicker'>4.2.3 · protocol overhead</div>", unsafe_allow_html=True)
        l,r = st.columns(2)
        with l:
            st.markdown("**Overhead (%)**")
            st.bar_chart(char_summary[["Overhead_pct"]], color="#ff9c68")
        with r:
            st.markdown("**Byte jaringan per pesan terkirim ke collector**")
            st.bar_chart(char_summary[["Byte_per_delivered"]], color="#5e8bff")
        st.markdown("<div class='section-kicker'>4.2.4 · per kondisi jaringan</div>", unsafe_allow_html=True)
        st.markdown("Pilih satu kondisi di atas untuk membedahnya. Tampilan semua kondisi mengikuti sembilan kondisi statis notebook.")
        if char_filter == "Semua kondisi":
            cc = cm.copy()
            cc["Kondisi"] = cc.condition.map(pretty_condition)
            pdr_pivot = cc.pivot_table(index="Kondisi", columns="scenario", values="pdr_pct", aggfunc="mean")
            pdr_pivot = pdr_pivot.rename(columns=CHAR_LABELS)
            st.markdown("**PDR menurut kondisi dan konfigurasi protokol**")
            st.bar_chart(pdr_pivot, color=["#c9f31d", "#5e8bff", "#a884ff", "#ff9c68", "#e6e6dd"])
            latency_pivot = cc.pivot_table(index="Kondisi", columns="scenario", values="median_ms", aggfunc="mean").rename(columns=CHAR_LABELS)
            st.markdown("**Median latency menurut kondisi**")
            st.line_chart(latency_pivot)
        st.markdown("<div class='note'><b>Interpretasi:</b> baca reliability, latency, dan overhead sebagai trade-off. CoAP NON tidak meminta konfirmasi; CoAP CON mengonfirmasi dengan retransmisi; MQTT QoS 0/1/2 memberikan tingkat jaminan pengiriman yang berbeda. Overhead byte berasal dari perhitungan injector simulasi, bukan packet capture fisik.</div>", unsafe_allow_html=True)
        with st.expander("Tabel ringkasan karakterisasi (rerata antar-run)"):
            st.dataframe(char_summary.rename(columns={"PDR_pct":"PDR (%)", "ACK_pct":"ACK (%)", "Median_ms":"Median latency (ms)", "Mean_ms":"Mean latency (ms)", "P95_ms":"P95 latency (ms)", "Overhead_pct":"Overhead (%)", "Byte_per_delivered":"Byte/pesan diterima", "jumlah_run":"Jumlah run"}).round(2), use_container_width=True)

with tab_method:
    st.markdown("<div class='section-kicker'>Pipeline eksperimen · dari observasi ke keputusan</div>", unsafe_allow_html=True)
    st.header("Dari udara, melewati jaringan, sampai collector")
    stages = [
        ("01", "Kumpulkan observasi OpenAQ", "Skrip mengambil lokasi di Indonesia yang memiliki sensor PM2.5. Beberapa sensor PM2.5 di satu lokasi digabung; nilai negatif dan timestamp/nilai kosong dibuang. Data per jam disimpan bersama nama lokasi dan sensor.", "OpenAQ-dataset/fetch_pm25_openaq.py"),
        ("02", "Pilih stasiun yang layak", "Jendela hingga 30 hari terbaru yang tersedia diprofilkan. Stasiun dipilih bila punya sedikitnya 120 observasi dan mencakup sekurangnya dua kategori setelah rata-rata bergerak 24 jam. Kelengkapan dicatat sebagai informasi, bukan syarat seleksi." , "Ambang pilihan: ≥120 observasi · ≥2 kategori"),
        ("03", "Bentuk payload simulasi", "Data diurutkan per waktu. Nilai PM2.5 memakai rolling mean 24 jam dengan minimum 18 observasi. Kategori ditetapkan: normal ≤15 µg/m³, warning >15 sampai 37.5, critical >37.5. Sampel berstrata per node/kategori membentuk 600 pesan yang sama untuk semua skenario.", "OpenAQ-dataset/data/pm25_payload.csv → build_messages()"),
        ("04", "Analisis trace CAIDA dan bentuk kondisi jaringan", "Bab 4 meringkas traces_parsed.csv: RTT dihitung dari trace replied dengan RTT positif; packet loss dihitung per monitor per jendela satu jam sebagai tries_lost/tries_total dan hanya dipakai bila jendela berisi ≥200 trace. Kuantil trace menjadi dasar karakterisasi rentang RTT/loss. Eksperimen kemudian mengemulasikan kondisi low/medium/high melalui proxy, bukan replay trace mentah: delay acak, loss UDP membuang datagram, dan loss TCP menjadi penalti retransmisi dengan backoff.", "CAIDA-dataset/results/traces_parsed.csv → kuantil → emulasi jaringan"),
        ("05", "Pilih protokol", "Setiap node mengamati ACK dalam sliding window maksimum 10 pesan untuk memperbarui estimasi RTT dan loss. Semua kategori—Normal, Warning, dan Critical—diproses oleh Fuzzy Decision Engine menggunakan tiga masukan: RTT, loss/failure estimator, dan PM2.5 24 jam. Skor kebutuhan reliabilitas >50 memilih MQTT QoS 1; skor ≤50 memilih CoAP CON.", "fuzzy_engine/decision_engine.py · simulation/adaptive_scheme.py"),
        ("06", "Kirim dan ukur", "MQTT melewati broker Mosquitto; CoAP dikirim ke resource collector. Collector mencatat penerimaan pertama per ID pesan. Hasil per pesan menyimpan kategori, protokol, skor, ACK, keberhasilan, latensi, dan ukuran payload; ringkasan run mencatat byte TCP/UDP, byte total dan durasi.", "results*/comparative/{messages,runs}.csv"),
    ]
    for num, title, desc, detail in stages:
        a, b = st.columns([0.08, .92])
        a.markdown(f"<div class='eyebrow' style='font-size:15px;padding-top:8px'>{num}</div>", unsafe_allow_html=True)
        b.markdown(f"### {title}\n{desc}\n\n<span class='small-muted'>{detail}</span>", unsafe_allow_html=True)
        st.divider()
    st.subheader("Bagaimana fuzzy membuat keputusan?")
    st.markdown("Tahap fuzzifikasi memetakan tiap masukan ke himpunan **rendah, sedang, tinggi** (untuk PM2.5: **normal, warning, critical**) dengan fungsi keanggotaan segitiga. Mesin inferensi mengevaluasi seluruh 27 kombinasi aturan RTT × loss × kategori PM2.5. Hasil aturan digabung lalu didefuzzifikasi menjadi skor 0–100. Batas keputusan implementasi adalah 50: skor di atasnya memilih MQTT QoS 1, selebihnya CoAP CON.")
    st.markdown("<div class='note'><b>Makna adaptasi:</b> PM2.5 tinggi menaikkan kebutuhan reliabilitas, sedangkan kualitas jaringan menentukan apakah protokol ber-ACK/retransmisi MQTT atau CoAP CON lebih sesuai. Keputusan memakai kategori tiap pesan dan estimasi jaringan terbaru pada node terkait.</div>", unsafe_allow_html=True)

with tab_data:
    st.markdown("<div class='section-kicker'>Asal data & batas interpretasi</div>", unsafe_allow_html=True)
    st.header("Data yang masuk ke eksperimen")
    payload_file = ROOT / "OpenAQ-dataset" / "data" / "pm25_payload.csv"
    meta_file = ROOT / "OpenAQ-dataset" / "data" / "stations_metadata.csv"
    if payload_file.exists():
        payload_path = payload_file
        payload = load_csv(str(payload_path), payload_path.stat().st_mtime)
        locations = payload.location.nunique() if "location" in payload else 0
        st.caption("Ringkasan berkas payload OpenAQ saat ini")
        a,b,c = st.columns(3)
        a.metric("Observasi per jam", f"{len(payload):,}")
        b.metric("Lokasi", str(locations))
        c.metric("Rentang PM2.5", f"{pd.to_numeric(payload.pm25, errors='coerce').min():.1f}–{pd.to_numeric(payload.pm25, errors='coerce').max():.1f} µg/m³")
        if "timestamp" in payload:
            payload["timestamp"] = pd.to_datetime(payload.timestamp, errors="coerce", utc=True)
        if {"timestamp", "pm25", "location"}.issubset(payload.columns):
            payload = payload.dropna(subset=["timestamp", "pm25"]).sort_values(["location", "timestamp"])
            roll_parts = []
            for loc, grp in payload.groupby("location"):
                grp = grp.sort_values("timestamp").set_index("timestamp").copy()
                grp["pm25_24h"] = grp.pm25.rolling("24h", min_periods=18).mean()
                grp["kategori"] = pd.cut(grp.pm25_24h, [-float("inf"), 15, 37.5, float("inf")], labels=CATEGORY_ORDER, right=True)
                roll_parts.append(grp.reset_index())
            profile = pd.concat(roll_parts, ignore_index=True)
            station = profile.groupby("location", observed=True).agg(
                Observasi_jam=("pm25", "size"), PM25_jam_mean=("pm25", "mean"),
                PM25_24h_valid=("pm25_24h", "count"), PM25_24h_mean=("pm25_24h", "mean"),
                PM25_24h_P95=("pm25_24h", lambda x: x.quantile(.95)),
            ).round(2)
            category_share = pd.crosstab(profile.location, profile.kategori, normalize="index").mul(100).round(1)
            st.markdown("**Profil stasiun dan kategori setelah rolling 24 jam**")
            a,b = st.columns([1.15,.85])
            with a:
                st.dataframe(station, use_container_width=True)
            with b:
                st.markdown("Kategori per lokasi (%)")
                st.dataframe(category_share, use_container_width=True)
            chart = profile.groupby([pd.Grouper(key="timestamp", freq="D"), "location"]).pm25.mean().unstack("location")
            st.markdown("**Rata-rata PM2.5 harian dalam berkas sumber**")
            st.line_chart(chart)
        with st.expander("Pratinjau observasi sumber"):
            st.dataframe(payload.head(100), use_container_width=True, hide_index=True)
    else:
        st.warning("Berkas OpenAQ payload tidak ditemukan; ringkasan data sumber tidak ditampilkan.")
    if meta_file.exists():
        metadata = load_csv(str(meta_file), meta_file.stat().st_mtime)
        with st.expander("Metadata lokasi dan periode pengambilan"):
            st.dataframe(metadata, use_container_width=True, hide_index=True)
    caida_file = ROOT / "CAIDA-dataset" / "results" / "traces_parsed.csv"
    if caida_file.exists():
        with st.expander("Analisis trace CAIDA · sesuai perhitungan Bab 4.1.2"):
            caida = load_csv(str(caida_file), caida_file.stat().st_mtime)
            required = {"monitor", "ts", "replied", "rtt_ms", "tries_total", "tries_lost"}
            if required.issubset(caida.columns):
                for col in ("ts", "replied", "rtt_ms", "tries_total", "tries_lost"):
                    caida[col] = pd.to_numeric(caida[col], errors="coerce")
                rtt_values = caida.loc[(caida.replied == 1) & (caida.rtt_ms > 0), "rtt_ms"].dropna()
                caida["window"] = (caida.ts // 3600).astype("Int64")
                windows = caida.groupby(["monitor", "window"], dropna=True).agg(
                    n=("replied", "size"), tries_total=("tries_total", "sum"), tries_lost=("tries_lost", "sum")
                ).reset_index()
                windows["loss_pct"] = 100 * windows.tries_lost / windows.tries_total.replace(0, pd.NA)
                loss_values = windows.loc[windows.n >= 200, "loss_pct"].dropna()
                qs = [0.25, 0.50, 0.75, 0.95, 0.99]
                caida_quantiles = pd.DataFrame({
                    "Kuantil": ["P25", "P50", "P75", "P95", "P99"],
                    "RTT (ms)": rtt_values.quantile(qs).to_numpy(),
                    "Packet loss (%)": loss_values.quantile(qs).to_numpy(),
                }).round(2)
                c1,c2,c3,c4 = st.columns(4)
                c1.metric("Jumlah trace", f"{len(caida):,}")
                c2.metric("Monitor", f"{caida.monitor.nunique():,}")
                c3.metric("Trace replied", f"{100 * caida.replied.mean():.2f}%")
                c4.metric("Jendela loss valid", f"{len(loss_values):,}")
                st.dataframe(caida_quantiles, use_container_width=True, hide_index=True)
                if caida.ts.notna().any():
                    start = pd.to_datetime(caida.ts.min(), unit="s", utc=True)
                    end = pd.to_datetime(caida.ts.max(), unit="s", utc=True)
                    st.caption(f"Rentang trace (UTC): {start} — {end}. Loss memakai tries_lost / tries_total per monitor per jam, dengan minimal 200 trace per jendela.")
            else:
                st.warning(f"Kolom wajib tidak lengkap: {', '.join(sorted(required - set(caida.columns)))}")
    else:
        st.info("File CAIDA `results/traces_parsed.csv` tidak ditemukan; bagian analisis kuantil trace disembunyikan.")
    st.subheader("Sumber dan batas metodologi")
    st.markdown("- **OpenAQ:** observasi PM2.5 per jam menjadi isi payload. Rolling 24 jam menggunakan minimal 18 observasi; kategori mengikuti batas 15 dan 37.5 µg/m³. Dataset lokal merupakan snapshot hasil pengambilan; dashboard tidak mengambil data OpenAQ terbaru.\n- **CAIDA:** RTT diringkas dari trace yang replied dengan RTT positif. Loss dihitung per monitor dalam jendela satu jam (`tries_lost / tries_total`) dan hanya jendela dengan sedikitnya 200 trace dipakai. Trace menjadi dasar karakterisasi parameter; jaringan eksperimen tetap diemulasikan.\n- **Replikasi:** sampel payload dikontrol tetap (`DATA_SEED=0`); seed eksperimen jaringan 1–5 mengubah kondisi acak. Hasil diringkas antar seed agar variasi antar-run terlihat.\n- **Batas evaluasi:** PDR dihitung dari penerimaan payload pada collector, latensi dari kirim sampai penerimaan pertama, overhead dari byte jaringan proxy dibanding payload aplikasi. Nilai overhead mencakup pendekatan ukuran header IP yang ditambahkan simulator, jadi tidak setara dengan capture packet fisik.")
    st.download_button("Unduh pesan terfilter sebagai CSV", msg_filtered.to_csv(index=False).encode("utf-8"), file_name="hasil_pesan_terfilter.csv", mime="text/csv")

st.markdown("<br><div class='small-muted'>AEROLINK / SIMULATION STUDY &nbsp; · &nbsp; Sumber hasil dibaca dari CSV lokal proyek</div>", unsafe_allow_html=True)
