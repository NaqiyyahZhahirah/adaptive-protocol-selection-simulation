# R2.4 Keputusan cold start dan fase 10 pesan pertama per node. Unit analisis: run. n = 5 per sel. Statistik: rata-rata ± SD sampel; untuk seq=0 window awal kosong berdasarkan inisialisasi. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | protocol | Jumlah run | Jumlah seed | persen_n | persen_mean | persen_sd | persen_ci_low | persen_ci_high | kelompok_pesan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Delay tinggi × loss tinggi [dhigh_lhigh] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay tinggi × loss rendah [dhigh_llow] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay tinggi × loss sedang [dhigh_lmedium] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay rendah × loss tinggi [dlow_lhigh] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay rendah × loss rendah [dlow_llow] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay rendah × loss sedang [dlow_lmedium] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay sedang × loss tinggi [dmedium_lhigh] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay sedang × loss rendah [dmedium_llow] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay sedang × loss sedang [dmedium_lmedium] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Kondisi berganti-ganti (dynamic) | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | pesan pertama per node; window awal kosong |
| Delay tinggi × loss tinggi [dhigh_lhigh] | CoAP CON | 5 | 5 | 5 | 86.4 | 0.8944271909999159 | 85.28942195792088 | 87.51057804207913 | 10 pesan pertama per node; fase awal |
| Delay tinggi × loss tinggi [dhigh_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 13.6 | 0.8944271909999159 | 12.48942195792088 | 14.710578042079119 | 10 pesan pertama per node; fase awal |
| Delay tinggi × loss rendah [dhigh_llow] | CoAP CON | 5 | 5 | 5 | 86.0 | 0.0 | 86.0 | 86.0 | 10 pesan pertama per node; fase awal |
| Delay tinggi × loss rendah [dhigh_llow] | MQTT QoS 1 | 5 | 5 | 5 | 14.0 | 0.0 | 14.0 | 14.0 | 10 pesan pertama per node; fase awal |
| Delay tinggi × loss sedang [dhigh_lmedium] | CoAP CON | 5 | 5 | 5 | 86.0 | 0.0 | 86.0 | 86.0 | 10 pesan pertama per node; fase awal |
| Delay tinggi × loss sedang [dhigh_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 14.0 | 0.0 | 14.0 | 14.0 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss tinggi [dlow_lhigh] | CoAP CON | 5 | 5 | 5 | 99.6 | 0.8944271909999159 | 98.48942195792087 | 100.71057804207912 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss tinggi [dlow_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 0.4 | 0.894427190999916 | -0.7105780420791196 | 1.5105780420791195 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss rendah [dlow_llow] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss rendah [dlow_llow] | MQTT QoS 1 | 5 | 5 | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss sedang [dlow_lmedium] | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | 10 pesan pertama per node; fase awal |
| Delay rendah × loss sedang [dlow_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss tinggi [dmedium_lhigh] | CoAP CON | 5 | 5 | 5 | 86.0 | 3.4641016151377544 | 81.69874973836393 | 90.30125026163607 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss tinggi [dmedium_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 14.0 | 3.4641016151377544 | 9.698749738363931 | 18.30125026163607 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss rendah [dmedium_llow] | CoAP CON | 5 | 5 | 5 | 84.8 | 1.0954451150103321 | 83.43982523868348 | 86.16017476131651 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss rendah [dmedium_llow] | MQTT QoS 1 | 5 | 5 | 5 | 15.2 | 1.0954451150103324 | 13.839825238683485 | 16.560174761316514 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss sedang [dmedium_lmedium] | CoAP CON | 5 | 5 | 5 | 84.8 | 1.7888543819998317 | 82.57884391584176 | 87.02115608415824 | 10 pesan pertama per node; fase awal |
| Delay sedang × loss sedang [dmedium_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 15.2 | 1.7888543819998317 | 12.978843915841761 | 17.421156084158238 | 10 pesan pertama per node; fase awal |
| Kondisi berganti-ganti (dynamic) | CoAP CON | 5 | 5 | 5 | 88.4 | 6.54217089351845 | 80.27682193142158 | 96.52317806857843 | 10 pesan pertama per node; fase awal |
| Kondisi berganti-ganti (dynamic) | MQTT QoS 1 | 5 | 5 | 5 | 11.6 | 6.54217089351845 | 3.476821931421574 | 19.723178068578427 | 10 pesan pertama per node; fase awal |
