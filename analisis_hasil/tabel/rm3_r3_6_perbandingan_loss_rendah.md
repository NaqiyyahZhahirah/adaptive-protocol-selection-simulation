# R3.6 Latensi adaptif dibanding kedua baseline pada kondisi loss rendah. Unit analisis: run. n = 5 per sel. Statistik: rata-rata per-run antar-seed; tanda lambat hanya berdasarkan nilai mean. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | metric | adaptive_mean_ms | mqtt_qos1_mean_ms | coap_con_mean_ms | adaptive_lebih_lambat_dari_keduanya |
| --- | --- | --- | --- | --- | --- |
| Delay rendah × loss rendah [dlow_llow] | latency_median | 14.616999999999999 | 19.93 | 18.95 | False |
| Delay rendah × loss rendah [dlow_llow] | latency_p95 | 56.345499999999944 | 1478.452599999998 | 39.15889999999997 | False |
| Delay sedang × loss rendah [dmedium_llow] | latency_median | 78.625 | 86.706 | 70.873 | False |
| Delay sedang × loss rendah [dmedium_llow] | latency_p95 | 397.45609999999954 | 1726.793699999999 | 125.09059999999995 | False |
| Delay tinggi × loss rendah [dhigh_llow] | latency_median | 153.44 | 155.857 | 150.72600000000003 | False |
| Delay tinggi × loss rendah [dhigh_llow] | latency_p95 | 745.9232999999983 | 1655.9488999999994 | 208.27549999999928 | False |
