# R2.2 Perbandingan keputusan Warning dan Critical pada kondisi sama. Unit analisis: run. n = 5 per sel. Statistik: selisih dalam poin persentase. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | protocol | critical | normal | warning | selisih_warning_minus_critical_poin_persentase |
| --- | --- | --- | --- | --- | --- |
| Delay tinggi × loss tinggi [dhigh_lhigh] | CoAP CON | 1.0 | 43.2 | 29.5 | 28.5 |
| Delay tinggi × loss tinggi [dhigh_lhigh] | MQTT QoS 1 | 99.0 | 56.8 | 70.5 | -28.5 |
| Delay tinggi × loss rendah [dhigh_llow] | CoAP CON | 1.0 | 93.6 | 68.9 | 67.9 |
| Delay tinggi × loss rendah [dhigh_llow] | MQTT QoS 1 | 99.0 | 6.4 | 31.1 | -67.9 |
| Delay tinggi × loss sedang [dhigh_lmedium] | CoAP CON | 1.0 | 61.3 | 35.6 | 34.6 |
| Delay tinggi × loss sedang [dhigh_lmedium] | MQTT QoS 1 | 99.0 | 38.7 | 64.4 | -34.599999999999994 |
| Delay rendah × loss tinggi [dlow_lhigh] | CoAP CON | 13.9 | 86.2 | 73.2 | 59.300000000000004 |
| Delay rendah × loss tinggi [dlow_lhigh] | MQTT QoS 1 | 86.1 | 13.8 | 26.8 | -59.3 |
| Delay rendah × loss rendah [dlow_llow] | CoAP CON | 82.3 | 100.0 | 98.7 | 16.400000000000006 |
| Delay rendah × loss rendah [dlow_llow] | MQTT QoS 1 | 17.7 | 0.0 | 1.3 | -16.4 |
| Delay rendah × loss sedang [dlow_lmedium] | CoAP CON | 36.5 | 96.6 | 86.1 | 49.599999999999994 |
| Delay rendah × loss sedang [dlow_lmedium] | MQTT QoS 1 | 63.5 | 3.4 | 13.9 | -49.6 |
| Delay sedang × loss tinggi [dmedium_lhigh] | CoAP CON | 1.2 | 43.3 | 31.0 | 29.8 |
| Delay sedang × loss tinggi [dmedium_lhigh] | MQTT QoS 1 | 98.8 | 56.7 | 69.0 | -29.799999999999997 |
| Delay sedang × loss rendah [dmedium_llow] | CoAP CON | 1.0 | 100.0 | 74.8 | 73.8 |
| Delay sedang × loss rendah [dmedium_llow] | MQTT QoS 1 | 99.0 | 0.0 | 25.2 | -73.8 |
| Delay sedang × loss sedang [dmedium_lmedium] | CoAP CON | 1.1 | 65.4 | 44.5 | 43.4 |
| Delay sedang × loss sedang [dmedium_lmedium] | MQTT QoS 1 | 98.9 | 34.6 | 55.5 | -43.400000000000006 |
| Kondisi berganti-ganti (dynamic) | CoAP CON | 7.7 | 77.5 | 50.8 | 43.099999999999994 |
| Kondisi berganti-ganti (dynamic) | MQTT QoS 1 | 92.3 | 22.5 | 49.2 | -43.099999999999994 |
