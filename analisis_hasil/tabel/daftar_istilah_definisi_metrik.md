# Daftar istilah dan definisi metrik untuk Bab III. Unit analisis: definisi metrik. n = 10 per sel. Statistik: definisi dan rumus; siap disalin dan disunting. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| PDR | Persentase pesan yang diterima collector dari semua pesan yang dikirim. | 100 × n_recv / n_sent; tampilkan n_sent − n_recv. | % | Run |
| Rasio ACK | Persentase pesan dengan ACK protokol; tidak sama dengan PDR. | 100 × mean(acked) dalam run. | % | Run |
| Latensi median/mean/P95 | Waktu dari pengiriman sampai penerimaan; hanya pesan diterima dan tercatat. | Hitung tiap statistik per run, lalu ringkas antar-seed. | ms | Run; pesan diterima sebagai sampel |
| Overhead komunikasi terhitung | Byte non-payload menurut pencatatan Network Injector; bukan packet capture atau overhead teoretis. | 100 × (wire_total − payload_bytes_total) / wire_total. | % | Run |
| Byte jaringan terhitung per pesan diterima | wire_total dibagi pesan diterima. | wire_total / n_recv. | byte/pesan | Run |
| Persentase perubahan relatif (Δ) | Perubahan adaptif terhadap baseline untuk kondisi dan seed sama. | 100 × (adaptif − baseline) / baseline. | % | Pasangan seed |
| Estimasi RTT berbasis ACK | Ringkasan delay dari ACK; dapat dipengaruhi antrean, protokol, dan timeout. | Median estimator_rtt_ms per run. | ms | Run |
| Estimasi loss berbasis kegagalan percobaan pertama | Loss ekuivalen per arah dari kegagalan awal; bukan packet loss jaringan terukur. | Median estimator_delivery_failure_pct per run. | % | Run |
| Kategori kritikalitas operasional | Normal/Warning/Critical berdasarkan PM2.5 rolling 24 jam; bukan klasifikasi WHO. | Normal ≤15; Warning >15–37,5; Critical >37,5. | µg/m³ | Pesan/run |
| CI 95% | Interval informasi antar-run/seed berbasis distribusi-t; n=5 kecil. | mean ± t(0,975; n−1) × SD/√n. | sesuai metrik | Run atau pasangan seed |
