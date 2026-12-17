# Ringkasan hasil utama Bab IV

Ringkasan berikut bersifat deskriptif dan hanya membandingkan rata-rata Δ relatif antar-pasangan seed pada kondisi yang tersedia.

| baseline   | metric         | arah_ringkas   |   jumlah_kondisi |
|:-----------|:---------------|:---------------|-----------------:|
| coap_con   | latency_median | lebih baik     |                2 |
| coap_con   | latency_median | lebih buruk    |                8 |
| coap_con   | latency_p95    | lebih baik     |                2 |
| coap_con   | latency_p95    | lebih buruk    |                8 |
| coap_con   | overhead_pct   | lebih baik     |                3 |
| coap_con   | overhead_pct   | lebih buruk    |                7 |
| coap_con   | pdr_pct        | lebih baik     |                5 |
| coap_con   | pdr_pct        | setara         |                5 |
| mqtt_qos1  | latency_median | lebih baik     |               10 |
| mqtt_qos1  | latency_p95    | lebih baik     |                8 |
| mqtt_qos1  | latency_p95    | lebih buruk    |                2 |
| mqtt_qos1  | overhead_pct   | lebih baik     |                7 |
| mqtt_qos1  | overhead_pct   | lebih buruk    |                3 |
| mqtt_qos1  | pdr_pct        | setara         |               10 |

Batas penting: lima seed bukan lima data PM2.5 independen; hasil tidak dinyatakan signifikan secara statistik.
