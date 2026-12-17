# R3.8 Ringkasan trade-off adaptif terhadap setiap baseline. Unit analisis: pasangan seed. n = 5 per sel. Statistik: jumlah kondisi berdasarkan arah rata-rata Δ; deskriptif, bukan uji signifikansi. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| baseline | metric | jumlah_kondisi_adaptif_lebih_baik | jumlah_kondisi_rata_rata_setara | jumlah_kondisi_adaptif_lebih_buruk | jumlah_kondisi_dengan_pasangan |
| --- | --- | --- | --- | --- | --- |
| MQTT QoS 1 | pdr_pct | 0 | 10 | 0 | 10 |
| MQTT QoS 1 | latency_median | 10 | 0 | 0 | 10 |
| MQTT QoS 1 | latency_p95 | 8 | 0 | 2 | 10 |
| MQTT QoS 1 | overhead_pct | 7 | 0 | 3 | 10 |
| CoAP CON | pdr_pct | 5 | 5 | 0 | 10 |
| CoAP CON | latency_median | 2 | 0 | 8 | 10 |
| CoAP CON | latency_p95 | 2 | 0 | 8 | 10 |
| CoAP CON | overhead_pct | 3 | 0 | 7 | 10 |
