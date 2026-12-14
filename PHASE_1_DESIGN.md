# Phase 1 Design: Event Ledger dan Application Impairment Middleware

**Tujuan:** menetapkan API dan test contract sebelum implementasi Tahap 1.  
**Status:** untuk review. Dokumen ini bukan implementasi.  
**Batas:** tidak mengubah Python, konfigurasi, dependency, atau hasil eksperimen.

## 1. Sasaran dan non-sasaran

Tahap 1 menyediakan model event, profil impairment immutable, ledger lifecycle, sampler deterministic, dan AIM yang dapat dipanggil secara asynchronous. AIM hanya mengetahui pesan, profil, ledger port, clock/sleeper, dan delivery sink abstrak.

Tahap ini **tidak** menghubungkan AIM ke MQTT, CoAP, Collector, Adaptive Controller, runner, CSV, atau database; tidak menentukan application deadline final; tidak menjalankan sensitivity analysis synthetic failure; tidak mengubah perilaku atau output eksperimen.

## 2. API konkret yang diusulkan

Nama di bawah adalah kontrak calon API. Implementasi boleh memilih nama kelas setara setelah review, tetapi semantik dan invariant harus dipertahankan.

### 2.1 Identitas pesan dan envelope

```text
MessageKey (frozen):
    run_id: str
    node: str
    msg_id: int | str

MessageEnvelope (frozen):
    key: MessageKey
    payload: bytes
    protocol: str                 # label observasi, contoh mqtt_qos1/coap_con
    metadata: tuple[(str, JSONScalar), ...]  # opsional, immutable dan bukan payload baru
```

`MessageKey` adalah identitas idempotency yang diwajibkan. `protocol` **tidak** masuk ke kunci idempotency maupun common-random-number sampling. Payload bytes tidak dimutasi. Metadata menjadi salinan immutable untuk `condition_id`/category bila caller perlu; AIM tidak mengurai atau mengubah payload protokol.

`msg_id` pada payload current source adalah field JSON `m`; `node_simulator.build_messages()` menghasilkan ID global dengan `node_index * 1000 + seq`. Adapter protokol kelak bertanggung jawab membentuk `MessageEnvelope`; AIM tidak mengimpor kode protokol. File `simulation/message_metadata.py` tidak ditemukan pada source yang diaudit, jadi desain ini tidak menganggap file itu sudah ada.

### 2.2 Event model dan event types

```text
Event (frozen):
    event_id: str                 # unik dalam ledger
    sequence: int                 # urutan append ledger
    key: MessageKey | None        # None untuk event run-level
    event_type: EventType
    timestamp_ns: int             # monotonic_ns; bukan Unix wall time
    source: str                   # runner / protocol_adapter / aim / delivery_sink
    protocol: str | None
    attempt_id: str | None
    details: tuple[(str, JSONScalar), ...]  # immutable, terstruktur
    visibility: Visibility        # OBSERVABLE atau SIMULATOR_INTERNAL
```

`EventType` minimum:

- `RUN_STARTED`, `RUN_CLOSED`
- `MESSAGE_DISPATCHED`
- `PROTOCOL_ACCEPTED`
- `PROTOCOL_RESPONSE_OBSERVED` (tipe/kode/MID/token disimpan di details)
- `APPLICATION_DELIVERY_STARTED`
- `APPLICATION_DELIVERY_SUCCEEDED`
- `APPLICATION_DELIVERY_FAILED` (khusus synthetic failure yang diputus AIM)
- `APPLICATION_DELIVERY_TIMEOUT`
- `APPLICATION_DELIVERY_LATE`
- `DUPLICATE_OBSERVED`
- `MESSAGE_CENSORED`
- `AIM_PROCESSING_ERROR`

Event protocol per attempt boleh berulang dan tidak menggandakan pesan logis. `PROTOCOL_ACCEPTED` wajib memuat `evidence`/`source`: QoS1 PUBACK/QoS2 completion dapat menjadi bukti broker acceptance sesuai API; QoS0 tidak memiliki PUBACK, sementara Paho `publish()` return hanya bukti lokal queue/result, bukan broker acceptance. CoAP server ingress/response adalah bukti yang berbeda. Ledger tidak menyimpulkan acceptance sendiri.

`Event` immutable secara dalam: jangan menyimpan dict/list mutable sebagai `details`; normalisasikan ke tuple pasangan scalar yang didukung JSON. Payload tidak disalin ke setiap event; gunakan key dan detail ringkas.

### 2.3 ImpairmentProfile dan keputusan per pesan

```text
ImpairmentProfile (frozen):
    profile_id: str
    sampling_group: str           # identitas perbandingan; sama antar protocol
    condition_id: str             # mis. dlow_llow
    block_id: int | str           # 0/static atau blok dinamis stabil
    seed: int
    delay_low_ms: float
    delay_high_ms: float
    p_fail: float                 # eksperimen utama wajib 0.0
    sampler_version: str

ImpairmentDecision (frozen, internal AIM):
    key: MessageKey
    profile_id: str
    delay_ms: float
    synthetic_failure: bool
    delay_uniform: float          # internal reproducibility record
    failure_uniform: float | None
```

Validasi profile: finite numeric; `0 <= delay_low_ms < delay_high_ms`; `0 <= p_fail <= 1`; `seed` integer; identifier nonempty. Range harus berasal dari interval kontrak setelah rounding policy disepakati. Nilai uniform memakai interval komputasional `[low, high)`; batas akhir high dalam kontrak bersifat measure-zero untuk distribusi kontinu dan tidak perlu dicapai. Tidak menerapkan pembagian dua.

Profil memuat `condition_id` dan `block_id` snapshot yang dibuat caller saat dispatch. Profil frozen dan decision disimpan sekali; perubahan kondisi global tidak dapat memodifikasinya.

### 2.4 Stable deterministic uniform sampler

```text
StableSampler.uniform01(
    *, seed, sampling_group, condition_id, block_id,
    node, msg_id, component, sampler_version
) -> float

StableSampler.sample(profile, key) -> ImpairmentDecision
```

Konstruksi yang diusulkan: serialisasi kanonis dengan field length-prefix/JSON canonical encoding, domain separation (`delay` versus `failure`), lalu SHA-256. Ubah digest 256-bit menjadi `u = int(digest, 16) / 2**256`, sehingga `0 <= u < 1`; map delay dengan `low + u * (high - low)`. Hindari Python built-in `hash()` dan urutan field yang tidak ditetapkan.

Common random numbers:

- Kunci sampling memuat `seed`, `sampling_group`, `condition_id`, `block_id`, `node`, `msg_id`, komponen dan versi sampler.
- Kunci **tidak** memuat `protocol`, `run_id` atau nama skenario perbandingan. Dengan demikian pendekatan MQTT/CoAP yang dibandingkan dengan seed/profile/pesan sama memperoleh nilai delay sama walau `run_id` berbeda.
- `sampling_group` mencegah collision antar keluarga eksperimen; nilainya sama untuk pendekatan yang harus dipasangkan.
- Failure memakai domain/kunci komponen berbeda. Pada Phase 1 eksperimen utama `p_fail=0`, maka `synthetic_failure=False` secara konstruktif; uniform failure boleh tidak dihitung.
- Simpan sampler version dan profile ID agar perubahan format key pada masa depan tidak mengubah arti run lama.

SHA-256 digest-to-uniform menghasilkan kisi diskret dengan resolusi sangat tinggi, bukan real-valued uniform sempurna; ini cukup untuk sampling numerik simulasi dan harus dicatat sebagai implementasi PRNG/hash-based deterministic sampling.

### 2.5 ExperimentState / Ledger

Interface minimal:

```text
ExperimentLedger:
    start_run(run_id, metadata) -> None
    record(event: Event) -> Event
    record_dispatched(envelope, timestamp_ns=None) -> Event
    record_protocol_accepted(key, protocol, evidence, attempt_id=None, timestamp_ns=None)
    record_protocol_response(key, protocol, response_kind, status, attempt_id=None, details=...)
    record_delivery_started(key, profile_id, timestamp_ns=None)
    record_delivery_succeeded(key, receipt_id=None, timestamp_ns=None) -> DeliveryReceipt
    record_delivery_failed(key, reason, timestamp_ns=None)
    record_timeout(key, deadline_ns, timestamp_ns=None)
    record_late_delivery(key, receipt_id=None, timestamp_ns=None)
    record_duplicate(key, source, attempt_id=None, timestamp_ns=None)
    record_censored(key, close_reason, timestamp_ns=None)
    state_for(key) -> MessageStateView
    events_for(key) -> tuple[Event, ...]
    feedback_view() -> ControllerFeedbackView
    close_run(status, timestamp_ns=None) -> None
```

`MessageStateView` adalah projection dari event, bukan satu state mutabel tunggal:

```text
MessageStateView:
    key
    dispatched_at_ns
    protocol_acceptances: tuple[Event, ...]
    protocol_responses: tuple[Event, ...]
    application_started_at_ns | None
    application_status: NOT_STARTED | IN_PROGRESS | SUCCEEDED | FAILED_SYNTHETIC |
                        TIMED_OUT_PENDING | LATE_SUCCEEDED | CENSORED_PENDING | ERROR
    first_delivery_at_ns | None
    deadline_ns | None
    duplicate_count
```

Timeout adalah fakta observasi pada horizon, bukan bukti terminal hilang. Jika setelah timeout receipt muncul, ledger menyimpan `APPLICATION_DELIVERY_LATE` dan projection menjadi `LATE_SUCCEEDED`; event timeout tetap ada. `DUPLICATE_OBSERVED` adalah event orthogonal dan tidak mengganti status pesan utama. `MESSAGE_CENSORED` hanya ditambahkan ketika run ditutup sementara outcome belum diketahui.

Ledger Tahap 1 boleh in-memory dengan interface yang dapat diuji. Persistence JSONL/CSV masuk integrasi runner berikutnya; jangan menyebut in-memory ledger tahan restart. Semua update dipanggil pada event loop tunggal. Callback thread harus di-handoff oleh adapter menggunakan `loop.call_soon_threadsafe` sebelum memanggil ledger; ledger tidak mengimpor/mengelola Paho thread.

`feedback_view()` hanya mengembalikan fakta observable (dispatch, protocol result yang diamati, receipt, timeout/late), tidak `ImpairmentDecision`, nilai uniform draw, atau probabilitas internal. Adapter/controller kelak menerima view terbatas, bukan akses ke seluruh detail internal AIM.

### 2.6 Aturan validasi transisi

Ledger mempertahankan append-only event history; proyeksi status menerapkan aturan berikut. Timestamp monotonic mengatur waktu kejadian, `sequence` mengatur urutan penerimaan ledger. Event yang datang terlambat dari thread dapat di-append setelah event dengan timestamp lebih baru; jangan mengubah histori. Tandai ordering anomaly dan validasi berdasarkan event/time causality.

| Event | Prasyarat dan efek |
|---|---|
| `MESSAGE_DISPATCHED` | Satu kali per key. Membuat lifecycle; duplikasi dispatch untuk key sama ditolak kecuali caller mencatat replay sebagai attempt yang memang terpisah. |
| `PROTOCOL_ACCEPTED` | Memerlukan dispatch. Boleh berulang per evidence/attempt; tidak mengubah status aplikasi. |
| `PROTOCOL_RESPONSE_OBSERVED` | Memerlukan dispatch; dapat terjadi sebelum/selama/setelah AIM; tidak berarti application success. |
| `APPLICATION_DELIVERY_STARTED` | Memerlukan dispatch dan satu profil snapshot; satu kali untuk first logical admission. Duplikat hanya `DUPLICATE_OBSERVED`. Protocol acceptance boleh belum tercatat dari sisi observer bila callback event terlambat, tetapi source evidence dicatat saat event diterima. |
| `APPLICATION_DELIVERY_SUCCEEDED` | Memerlukan delivery started; hanya receipt unik pertama mengubah outcome menjadi success. Receipt berulang menjadi duplicate. Jika deadline sudah dicatat, tambahkan late event dan outcome `LATE_SUCCEEDED`, bukan hapus timeout. |
| `APPLICATION_DELIVERY_FAILED` | Memerlukan delivery started dan keputusan AIM internal `synthetic_failure=True`; tidak boleh dibuat oleh protocol timeout atau exception. Phase 1 primary profile p_fail=0, jadi transisi ini tidak dicapai pada test utama. |
| `APPLICATION_DELIVERY_TIMEOUT` | Memerlukan dispatch; disertai deadline dan waktu pemeriksaan. Jika belum sukses/failed, menjadi `TIMED_OUT_PENDING`; tidak membatalkan task atau protocol exchange. |
| `DUPLICATE_OBSERVED` | Memerlukan key yang sudah dispatched/terdaftar. Tidak menambah receipt atau membuat impairment decision/delivery baru. |
| `MESSAGE_CENSORED` | Run ditutup sebelum status aplikasi dapat diselesaikan. Status menjadi `CENSORED_PENDING`; bukan success/failure. |
| `AIM_PROCESSING_ERROR` | Error internal/sink dibedakan dari synthetic failure. Simpan exception type/message ringkas, tandai `ERROR`, lalu propagate ke pemanggil sesuai kontrak. |

Call order antara thread/callback tidak boleh digunakan untuk menciptakan hasil palsu. Jika event timestamp secara kausal mustahil (mis. delivery started sebelum dispatch time), record sebagai validation error dan gagalkan test/run; jangan silently reorder timestamp.

### 2.7 Application Impairment Middleware

Interface decoupled:

```text
ApplicationDeliverySink = async callable(
    envelope: MessageEnvelope,
    *, profile_id: str,
    decision_id: str
) -> DeliveryReceipt

ApplicationImpairmentMiddleware(
    *, sampler: StableSampler,
    ledger: ExperimentLedgerWriter,
    clock_ns: Callable[[], int],
    sleep: Callable[[float], Awaitable[None]]
)

async process(
    envelope: MessageEnvelope,
    profile: ImpairmentProfile,
    sink: ApplicationDeliverySink
) -> AIMResult
```

`DeliveryReceipt` adalah data generik (`receipt_id`, `received_at_ns`, status unique/duplicate), bukan `Collector` object. `sink` disuntikkan oleh adapter. AIM tidak import MQTT, aiocoap, collector, fuzzy engine atau runner.

`AIMResult` memuat `key`, `profile_id`, `status`, `delay_ms`, `started_at_ns`, `finished_at_ns`, receipt jika ada, dan duplicate marker. Detail `synthetic_failure`/uniform draws adalah internal-only dan tidak masuk `ControllerFeedbackView`.

Algoritma konseptual:

1. Validasi key/profile dan reserve idempotency key sebelum `await` pertama.
2. Jika key sudah terdaftar: append `DUPLICATE_OBSERVED`; jangan draw ulang, sleep, atau panggil sink. Kembalikan duplicate reference tanpa menahan pesan lain.
3. Catat `APPLICATION_DELIVERY_STARTED`; sample decision stabil satu kali dan simpan internal decision.
4. Jalankan `await sleep(delay_ms / 1000)` untuk pesan ini. Tidak ada global lock/semaphore/worker serial wajib; operasi pesan lain tetap dapat berjalan.
5. Jika keputusan synthetic failure (future sensitivity profile), catat `APPLICATION_DELIVERY_FAILED`, jangan panggil sink. Untuk `p_fail=0`, selalu lanjut ke sink.
6. Panggil sink dan tunggu `DeliveryReceipt`. Catat success/late berdasarkan ledger deadline facts yang tersedia; jangan menyamakan exception sink dengan synthetic failure.
7. Pada exception: catat `AIM_PROCESSING_ERROR`, tandai operasi error, lalu re-raise. Jangan menelan exception atau melaporkannya sebagai delivered.

Deadline timer tidak dibuat AIM pada Phase 1. Orchestrator kelak menulis timeout/censor event; AIM yang masih berjalan tidak otomatis dibatalkan. Jika ia sukses sesudah timeout, ledger mencatat late delivery. Kebijakan drain dan deadline final ditunda sampai keputusan disetujui.

## 3. Relasi antarkomponen

```text
Protocol adapter
  ├─ record_dispatched / protocol events ───────┐
  ├─ creates MessageEnvelope + immutable profile│
  └─ calls AIM.process(envelope, profile, sink) │
                                                ▼
                                      ExperimentLedger
                                                ▲
ApplicationImpairmentMiddleware ────────────────┤
  ├─ StableSampler (internal decision)         │
  └─ injected ApplicationDeliverySink ──> delivery recipient
                                                │
                                      ControllerFeedbackView
                                      (observable-only projection)
```

`delivery recipient` pada Phase 1 adalah test sink. Pada tahap berikutnya collector adapter dapat dipasang tanpa membuat AIM bergantung pada Collector class. Adaptive Controller belum terhubung dan tidak mendapat access ke internal simulator decision.

## 4. Unit test plan Tahap 1

File yang direncanakan: `tests/test_experiment_state.py` dan `tests/test_application_impairment.py`. Gunakan unittest/pytest yang tersedia setelah environment diverifikasi; desain test tidak memerlukan broker, CoAP server, jaringan, atau eksperimen.

### Sampler dan common random numbers

1. **Lintas proses:** jalankan helper sampler pada dua subprocess Python dengan key/profile identik dan bandingkan output byte-for-byte; juga pastikan perubahan `PYTHONHASHSEED` tidak mengubah hasil.
2. **Uniform interval:** untuk seed dan sekumpulan fixed `msg_id`, semua nilai berada pada batas `[low, high)`; uji pemetaan `low + u*(high-low)` secara exact dari uniform01. Tambahkan fixed-seed bucket-frequency check dengan jumlah sample dan toleransi ditetapkan agar tidak flaky; jangan jadikan goodness-of-fit statistik satu test sebagai klaim kualitas RNG.
3. **Boundary:** nilai `u=0` memberi low; nilai terbesar yang representable `<1` tetap di bawah high; validasi interval kosong/terbalik/nonfinite ditolak.
4. **Common random numbers:** profil dengan seed, sampling_group, condition, block, node, msg_id sama tetapi `protocol` dan `run_id` berbeda menghasilkan delay identik.
5. **Domain separation:** `delay` dan `failure` tidak memakai draw yang sama; sampler_version berubah menghasilkan stream terpisah.
6. **Seed/profile sensitivity:** mengubah seed, condition/block, node, msg_id, atau sampling_group dapat mengubah draw; test jangan mensyaratkan setiap pasangan selalu berbeda secara matematis, hanya cek key encoding domain dan beberapa fixed vectors yang diketahui.

### Ledger dan lifecycle

1. Dispatch → accepted → delivery started → success memproyeksikan status success.
2. Protocol response tidak mengubah application status menjadi success.
3. Synthetic failure hanya sah setelah delivery started dan keputusan internal true; `p_fail=0` path tidak dapat menghasilkannya.
4. Timeout menyisakan `TIMED_OUT_PENDING`; event sukses sesudahnya menghasilkan `LATE_SUCCEEDED` sambil mempertahankan timeout event.
5. Close dengan pending menghasilkan `CENSORED_PENDING`, bukan failed/succeeded.
6. Duplicate event menambah duplicate count tetapi tidak menambah unique receipt atau aplikasi delivery baru.
7. Invalid transition (success sebelum dispatch/start, dua dispatch untuk key sama, timestamp causality invalid) ditolak/ditandai eksplisit.
8. Timestamp default berasal dari injected `time.monotonic_ns`; fake clock test mengontrol timestamp; tidak menggunakan `time.time()` untuk durasi.
9. Controller feedback projection tidak memuat profile draw, uniform value, atau `p_fail` simulator.

### AIM dan concurrency

1. `p_fail=0` menghasilkan `synthetic_failure=False` untuk fixed vector dan tidak memanggil failure path.
2. Sink dipanggil tepat sekali untuk key unik, tidak dipanggil untuk duplicate.
3. Dua pesan dapat mencapai sink secara tumpang tindih: sink test menahan keduanya pada `asyncio.Event`, assert keduanya masuk sebelum gate dilepas. Ini membuktikan AIM tidak mewajibkan serial consumer.
4. Delay memakai sleeper injected dan durasi yang diberikan tepat dalam detik; test tidak memakai waktu nyata untuk menunggu ratusan milidetik.
5. Error sink mencatat `AIM_PROCESSING_ERROR`, tidak menulis success/failure sintetis, dan dipropagasikan.
6. Snapshot profile tidak berubah sesudah object source/global condition diganti; karena profile frozen dan value-only, AIM memakai nilai snapshot awal.
7. Dua invocation serentak dengan key sama menghasilkan satu sampling dan satu sink call; winner/duplicate result terdefinisi. Pesan dengan key berbeda tetap paralel.
8. Tidak ada global semaphore/lock yang mencakup `sleep()` atau pemanggilan sink; idempotency reservation lock bila diperlukan hanya melindungi operasi map singkat.

## 5. Kompatibilitas dengan source sekarang

### Yang cocok

- `node_simulator.build_messages()` sudah menyediakan `msg_id`, `payload` sebagai bytes, `seq`, node ditentukan loop runner, dan payload JSON memiliki field `m` yang sama dengan `msg_id`.
- MQTT dan CoAP sender saat ini mengirim `msg["payload"]` apa adanya. Envelope dapat membungkus data ini tanpa mengubah komposisi/payload PM2.5.
- `run_experiment.run_one()` memiliki `run_id`, `node`, `cond_name`, seed dan `msg_id`; kelak dapat membentuk `MessageKey` dan `ImpairmentProfile` pada dispatch.
- `ConditionDriver` sudah membedakan static/dynamic dan schedule block global tiap 60 dispatch, tetapi memakai `Condition`/`make_schedule` dari `network_injector.py`. Penggantian ke profile baru perlu dilakukan pada runner phase, bukan Tahap 1.
- Event ledger/AIM dapat dibuat tanpa import library protocol; test Tahap 1 memakai pure Python/asyncio.

### Incompatibility/gap yang perlu ditangani pada tahap berikutnya

- Current sender tidak memanggil shared ingress; MQTT collector `on_message` dan CoAP `render_post` langsung mencatat payload. AIM belum dapat diintegrasikan tanpa adapter collector/protocol pada Tahap 2–4.
- `Collector.recv` hanya menyimpan first receipt in-memory `(perf_counter, via)`; belum ada event ledger, receipt status, queue stage, duplicate event, deadline, atau late delivery.
- Paho callback berjalan pada thread network; ledger single-event-loop tidak boleh dipanggil langsung dari callback. Adapter harus handoff thread-safe.
- CoAP `render_post()` saat ini mencatat aplikasi sebelum mereturn `CHANGED`; integrasi harus memisahkan response protocol dari AIM.
- Adaptive Controller membaca `acked`, `t_send`, `t_ack`; belum ada collector feedback view. Jangan menyambungkan controller langsung ke internal AIM decision.
- Existing dynamic condition updates mutable `Injector` state. Profile baru harus dibuat immutable per dispatch sebelum runner switch.
- `simulation/config.py` berisi RTT/loss range injector lama dan `requirements.txt` kosong. Phase 1 tidak perlu mengedit keduanya; konfigurasi delay baru akan diusulkan pada integrasi runner setelah review profile contract.
- `simulation/message_metadata.py` tidak ditemukan pada source yang diperiksa; desain `MessageEnvelope` adalah usulan baru, bukan API existing.
- `run_experiment.py` masih mengimpor `Condition`, `Injector`, `InjectorServer`, `make_schedule`. Tahap 1 tidak boleh menghapus/mengedit import tersebut; runner baru dibersihkan pada tahap runner sesuai Implementation Plan.

## 6. Keputusan yang sudah disetujui dan invariant

1. Common-random-number key tepat berisi `sampling_group`, `seed`, `condition_id`, `block_id`, `node`, `msg_id`, `component`, `sampler_version`; `protocol` dan `run_id` dikecualikan.
2. Static profile memakai `block_id=0`.
3. Sampler memakai SHA-256 deterministic uniform dengan encoding kanonis dan domain separation.
4. `delay_ms` disimpan sebagai float hasil sampler tanpa pembulatan; konversi ke detik dilakukan hanya saat memanggil sleeper.
5. Ledger Tahap 1 bersifat in-memory.
6. Duplicate concurrent invocation langsung mengembalikan `DuplicateReference`, tanpa menunggu, sampling, atau sink call baru.
7. Duplicate setelah invocation pertama sukses maupun error tetap menunjuk outcome pertama; error tidak memicu retry otomatis. Satu `MessageKey` hanya boleh menghasilkan satu impairment decision dan maksimal satu sink call selama ledger lifetime.
8. Timestamp event memakai `time.monotonic_ns()` dan diambil sedekat mungkin dengan occurrence; `sequence` terpisah dan hanya menunjukkan append order.
9. Adaptive hanya menerima observable feedback projection; internal decision audit tidak tersedia melalui API/controller view.

## 7. Pertanyaan terbuka yang tersisa

1. **Sampling group naming:** runner belum memiliki identifier formal; tentukan format yang sama untuk run pembanding tetapi berbeda antar keluarga eksperimen.
2. **Protocol accepted evidence:** tetapkan evidence per mode. QoS0 tidak memberikan broker acknowledgment; jangan mengisi acceptance broker dari Paho `publish()` return lokal.
3. **Application deadline:** nilai `T_app`, kapan deadline didaftarkan pada ledger, dan kebijakan PDR/close tetap perlu persetujuan metodologis. Aturan klasifikasi late sudah ditetapkan berdasarkan occurrence timestamp receipt terhadap deadline.
4. **Synthetic failure:** primary profile memakai `p_fail=0`; sensitivity model ditunda dan tidak diimplementasikan dalam Tahap 1.
5. **Audit access:** wiring capability `InternalAuditView` bagi test/runner harus mencegah capability atau ledger object diberikan kepada Adaptive.

## 7. Batas review

Tahap 1 boleh dimulai setelah API key/sampling, perilaku duplicate concurrent call, storage awal, dan event evidence disetujui. Setelah implementasi Tahap 1, laporkan file dan diff, jalankan hanya unit test Tahap 1, lalu berhenti untuk review. Collector/protocol adapter, fuzzy engine, runner, dependency, dan output penelitian tetap di luar scope tahap ini.
