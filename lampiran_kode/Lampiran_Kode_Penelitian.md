# LAMPIRAN KODE PENELITIAN

Lampiran ini menunjukkan bagian kode yang mendukung tahapan penelitian dari pengolahan data hingga penyajian hasil. Potongan ditampilkan untuk menjaga keterbacaan. Salinan lengkap modul yang dirujuk tersedia pada folder `kode_lengkap/` dalam paket lampiran ini. Kode dan data sumber proyek tidak diubah oleh dashboard.

> **Catatan versi:** listing berikut merepresentasikan snapshot kode proyek saat paket lampiran disusun. Sebelum naskah diserahkan, pastikan snapshot ini adalah versi yang menghasilkan CSV batch final yang digunakan pada tabel dan gambar Bab IV.

## Lampiran A. Pengolahan data PM2.5 OpenAQ

Skrip `OpenAQ-dataset/fetch_pm25_openaq.py` mengambil observasi PM2.5 per jam, menggabungkan sensor pada lokasi yang sama, dan menyeleksi stasiun berdasarkan jumlah observasi serta variasi kategori. Cuplikan berikut menunjukkan kriteria seleksi stasiun.

```python
def select_stations(profiles):
    """Seleksi berdasarkan jumlah observasi dan cakupan kategori."""
    eligible = [p for p in profiles
                if p["n_obs"] >= MIN_OBS and p["n_categories"] >= MIN_CATEGORIES]
    eligible.sort(key=lambda p: p["n_obs"], reverse=True)

    if len(eligible) <= N_STATIONS_MAX:
        return eligible

    chosen, covered = [], set()
    for p in eligible:
        cats = set()
        if p["pct_normal"]: cats.add("normal")
        if p["pct_warning"]: cats.add("warning")
        if p["pct_critical"]: cats.add("critical")
        if cats - covered:
            chosen.append(p)
            covered |= cats
        if len(chosen) == N_STATIONS_MAX:
            break
    for p in eligible:
        if len(chosen) >= N_STATIONS_MAX:
            break
        if p not in chosen:
            chosen.append(p)
    return chosen[:N_STATIONS_MAX]
```

Setelah data disimpan ke `OpenAQ-dataset/data/pm25_payload.csv`, simulator menghitung rata-rata bergerak 24 jam dan mengklasifikasikan setiap nilai yang valid. Kategori normal memiliki nilai sampai 15 µg/m³, warning di atas 15 sampai 37,5 µg/m³, dan critical di atas 37,5 µg/m³.

```python
def category(v):
    if v <= C.WHO_AQG:
        return "normal"
    return "warning" if v <= C.WHO_IT3 else "critical"


def load_points():
    """Rata-rata bergulir 24 jam per node (dengan riwayat sebelumnya)."""
    df = pd.read_csv(C.PAYLOAD_CSV)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    out = {}
    for name, g in df.groupby("location"):
        s = g.sort_values("timestamp").set_index("timestamp")["pm25"]
        roll = s.rolling("24h", min_periods=C.MIN_PERIODS).mean()
        pts = pd.DataFrame({"pm25": s, "pm25_24h": roll}).dropna()
        pts["category"] = pts["pm25_24h"].map(category)
        out[name] = pts
    return out
```

Komposisi pesan eksperimen merupakan sampel berstrata, bukan pencerminan langsung persentase kategori seluruh observasi OpenAQ. Konfigurasi alokasi ada di `simulation/config.py`; fungsi sampling ada di `simulation/node_simulator.py`. Pada snapshot ini total alokasi adalah 200 pesan untuk setiap kategori.

## Lampiran B. Parsing dan karakterisasi trace CAIDA

`CAIDA-dataset/parse_caida.py` mengurai jumlah percobaan dan percobaan yang gagal pada hop. Cuplikan ini memperlihatkan definisi penghitungannya.

```python
def parse_hops(hop_fields):
    """Hitung hop terjawab, hop diam, total percobaan, dan percobaan gagal."""
    answered = silent = tries_total = tries_lost = 0
    for h in hop_fields:
        if h == "q":
            silent += 1
            continue
        for resp in h.split(";"):
            parts = resp.split(",")
            if len(parts) != 3:
                continue
            try:
                n = int(parts[2])
            except ValueError:
                continue
            answered += 1
            tries_total += n
            tries_lost += n - 1
    return answered, silent, tries_total, tries_lost
```

Pada `CAIDA-dataset/analyze_caida.py`, packet loss metode B dihitung per monitor dan jendela satu jam. Jendela dengan kurang dari 200 trace tidak digunakan untuk distribusi loss.

```python
g = df.groupby(["monitor", "window"], observed=True)
win = pd.DataFrame({
    "n": g.size(),
    "tries_total": g["tries_total"].sum(),
    "tries_lost": g["tries_lost"].sum(),
})
win["loss_B"] = 100 * win["tries_lost"] / win["tries_total"].replace(0, np.nan)
win = win[win["n"] >= MIN_TRACES].reset_index()
loss = win["loss_B"].dropna()
```

Kuantil trace dipakai untuk mengkarakterisasi parameter jaringan. Eksperimen menjalankan emulasi delay/loss sesuai konfigurasi; simulator tidak melakukan replay trace CAIDA mentah.

## Lampiran C. Konfigurasi dan pembentukan pesan simulasi

Alokasi per node pada `simulation/config.py` mengatur jumlah pesan dari setiap kategori.

```python
ALLOCATION = {
    "Bogor Selatan":   {"normal": 40, "warning": 40, "critical": 40},
    "Jakarta Central": {"normal": 80, "warning": 40, "critical": 0},
    "Wedomartani":     {"normal": 0,  "warning": 40, "critical": 80},
    "Tabanan":         {"normal": 0,  "warning": 40, "critical": 80},
    "Padang2 Uluwatu": {"normal": 80, "warning": 40, "critical": 0},
}
```

`build_messages()` mengambil sampel dengan seed data tetap, mengurutkannya kronologis per node, lalu membuat payload JSON. Hasil aktual per node dan kategori dapat diperiksa di `messages.csv`.

## Lampiran D. Mesin fuzzy pemilihan protokol

`fuzzy_engine/decision_engine.py` mendefinisikan 27 aturan dari kombinasi kategori PM2.5, level packet loss, dan level RTT. Contoh tabel aturan kategori critical serta fungsi pemetaan skor ditunjukkan berikut.

```python
RULE_TABLE = {
    "critical": [["medium", "high", "high"],
                 ["high", "high", "high"],
                 ["high", "high", "high"]],
}


def map_to_protocol(score):
    """CoAP CON pada skor <= 50; selainnya MQTT QoS 1."""
    if round(score, 1) > 50.0:
        return {"protocol": "MQTT", "qos": 1}
    return {"protocol": "CoAP", "mode": "CON"}
```

Masukan fuzzy dibatasi ke domain variabel sebelum inferensi. Pada snapshot ini domain packet loss adalah 0–30% dan implementasi melakukan clipping nilai estimator ke batas domain.

```python
def compute_reliability(rtt_ms, packet_loss_pct, pm25_24h):
    _sim.input["rtt_ms"] = float(np.clip(rtt_ms, 0, RTT_MAX))
    _sim.input["packet_loss_pct"] = float(np.clip(packet_loss_pct, 0, LOSS_MAX))
    _sim.input["pm25_24h"] = float(np.clip(pm25_24h, 0, V_MAKS))
    _sim.compute()
    return _sim.output["reliability_need"]
```

## Lampiran E. Controller adaptif dan estimator jaringan

`simulation/adaptive_scheme.py` menyimpan sampel dalam sliding window maksimal 10 pesan. Estimator mengubah proporsi timeout percobaan pertama/kegagalan akhir menjadi taksiran loss per arah.

```python
def _refresh(self):
    obs = list(self.window)
    if not obs:
        return
    f = sum(1 for _, bad, _ in obs if bad) / len(obs)
    mean_dir = sum(n for _, _, n in obs) / len(obs)
    self.loss_pct = 100.0 * (1.0 - (1.0 - f) ** (1.0 / mean_dir))
    rtts = [r for r, bad, _ in obs if not bad and r is not None]
    self.rtt_ms = sum(rtts) / len(rtts) if rtts else None
```

Nilai estimator pada CSV diagnostik dapat melampaui domain fuzzy. Nilai tersebut adalah keluaran estimator berbasis timeout/ACK, bukan pengukuran langsung paket yang dibuang. Saat digunakan oleh fuzzy engine, nilai packet loss dibatasi ke domain 0–30%.

## Lampiran F. Emulasi jaringan, protokol, dan collector

Emulasi jaringan berada di `simulation/network_injector.py`. Delay satu arah diambil dari setengah rentang RTT kondisi; loss diuji secara acak. Dalam jalur UDP, datagram yang dianggap hilang tidak diteruskan. Dalam jalur TCP, loss dimodelkan sebagai penalti retransmisi/backoff dan byte retransmisi dihitung oleh injector.

Pengirim MQTT, pengirim CoAP, dan collector masing-masing berada di:

- `simulation/mqtt_scheme.py` — publikasi MQTT dan pengamatan ACK sesuai QoS.
- `simulation/coap_scheme.py` — pengiriman CoAP CON/NON dan penantian respons.
- `simulation/collector.py` — pencatatan penerimaan pertama berdasarkan ID pesan.

Implementasi lengkap ketiganya serta injector disertakan pada `kode_lengkap/`.

## Lampiran G. Orkestrasi eksperimen dan perhitungan metrik

`simulation/run_experiment.py` menjalankan skenario dan seed, mengumpulkan data per pesan dan per run, lalu menyimpannya ke CSV. Analisis metrik terdapat pada `analysis/metrics.py`.

```python
df["pdr_pct"] = 100 * df.n_recv / df.n_sent
df["overhead_pct"] = 100 * (df.wire_total - df.payload_bytes_total) / df.wire_total
df["bytes_per_delivered"] = df.wire_total / df.n_recv.replace(0, np.nan)
```

Untuk perubahan adaptif terhadap baseline, analisis notebook menghitung persentase perubahan pada pasangan seed terlebih dahulu, lalu merata-ratakan perubahan. Karena cara ini berbeda dari menghitung perubahan langsung dari dua rerata, naskah harus menyebutkan metode agregasi yang digunakan.

## Lampiran H. Interface Streamlit

Interface berada di `streamlit_interface/app.py`. Aplikasi membaca berkas hasil CSV, menghitung metrik untuk tampilan, menyediakan filter dataset/kondisi/seed, dan menggambar grafik dengan komponen bawaan Streamlit. Aplikasi tidak menjalankan ulang simulasi dan tidak mengubah CSV sumber.

Dependensi interface tercantum di `streamlit_interface/requirements.txt`. File `.env`, API key OpenAQ, virtual environment, dan pustaka pihak ketiga tidak disertakan dalam listing.

## Daftar kode sumber lengkap yang disertakan

Salinan lengkap sumber tersedia di `kode_lengkap/`, dikelompokkan berdasarkan alur penelitian: OpenAQ, CAIDA, pembentukan data, fuzzy, simulasi, analisis, dan interface. File CSV eksperimen dan data mentah tidak disalin ke folder listing kode.
