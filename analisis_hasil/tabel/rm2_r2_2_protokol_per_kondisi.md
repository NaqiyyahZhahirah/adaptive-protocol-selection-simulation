# R2.2 Persentase seluruh pesan adaptif per kondisi. Unit analisis: run. n = 5 per sel. Statistik: rata-rata ± SD sampel. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | protocol | Jumlah run | Jumlah seed | persen_n | persen_mean | persen_sd | persen_ci_low | persen_ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Delay tinggi × loss tinggi [dhigh_lhigh] | CoAP CON | 5 | 5 | 5 | 24.566666666666666 | 3.0060124935054935 | 20.834209175330162 | 28.29912415800317 |
| Delay tinggi × loss tinggi [dhigh_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 75.43333333333334 | 3.006012493505494 | 71.70087584199683 | 79.16579082466984 |
| Delay tinggi × loss rendah [dhigh_llow] | CoAP CON | 5 | 5 | 5 | 54.5 | 4.541475531146237 | 48.86101333425239 | 60.13898666574761 |
| Delay tinggi × loss rendah [dhigh_llow] | MQTT QoS 1 | 5 | 5 | 5 | 45.5 | 4.541475531146237 | 39.86101333425239 | 51.13898666574761 |
| Delay tinggi × loss sedang [dhigh_lmedium] | CoAP CON | 5 | 5 | 5 | 32.63333333333333 | 6.514300508198183 | 24.54476091882315 | 40.721905747843515 |
| Delay tinggi × loss sedang [dhigh_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 67.36666666666666 | 6.514300508198181 | 59.27809425215648 | 75.45523908117684 |
| Delay rendah × loss tinggi [dlow_lhigh] | CoAP CON | 5 | 5 | 5 | 57.766666666666666 | 1.1522924011629054 | 56.335906676738915 | 59.197426656594416 |
| Delay rendah × loss tinggi [dlow_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 42.233333333333334 | 1.1522924011629054 | 40.802573343405584 | 43.664093323261085 |
| Delay rendah × loss rendah [dlow_llow] | CoAP CON | 5 | 5 | 5 | 93.66666666666667 | 2.830881291910506 | 90.15166328331283 | 97.18167005002051 |
| Delay rendah × loss rendah [dlow_llow] | MQTT QoS 1 | 5 | 5 | 5 | 6.333333333333333 | 2.830881291910505 | 2.818329949979492 | 9.848336716687175 |
| Delay rendah × loss sedang [dlow_lmedium] | CoAP CON | 5 | 5 | 5 | 73.06666666666668 | 5.250132273465964 | 66.5477664368963 | 79.58556689643706 |
| Delay rendah × loss sedang [dlow_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 26.93333333333333 | 5.250132273465964 | 20.41443310356295 | 33.45223356310371 |
| Delay sedang × loss tinggi [dmedium_lhigh] | CoAP CON | 5 | 5 | 5 | 25.166666666666668 | 4.363675820528683 | 19.748447500483923 | 30.584885832849412 |
| Delay sedang × loss tinggi [dmedium_lhigh] | MQTT QoS 1 | 5 | 5 | 5 | 74.83333333333333 | 4.363675820528684 | 69.41511416715058 | 80.25155249951608 |
| Delay sedang × loss rendah [dmedium_llow] | CoAP CON | 5 | 5 | 5 | 58.6 | 1.7183648558375983 | 56.46636822272785 | 60.73363177727215 |
| Delay sedang × loss rendah [dmedium_llow] | MQTT QoS 1 | 5 | 5 | 5 | 41.4 | 1.7183648558375983 | 39.26636822272785 | 43.53363177727215 |
| Delay sedang × loss sedang [dmedium_lmedium] | CoAP CON | 5 | 5 | 5 | 36.99999999999999 | 3.739800945386146 | 32.35642380566561 | 41.64357619433438 |
| Delay sedang × loss sedang [dmedium_lmedium] | MQTT QoS 1 | 5 | 5 | 5 | 63.0 | 3.7398009453861465 | 58.356423805665614 | 67.64357619433439 |
| Kondisi berganti-ganti (dynamic) | CoAP CON | 5 | 5 | 5 | 45.33333333333333 | 8.832547134824068 | 34.36627754358445 | 56.300389123082205 |
| Kondisi berganti-ganti (dynamic) | MQTT QoS 1 | 5 | 5 | 5 | 54.66666666666667 | 8.83254713482407 | 43.699610876917795 | 65.63372245641554 |
