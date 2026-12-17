# Validasi jumlah pesan, kategori, dan penerimaan per run. Unit analisis: run. n = 1 per baris per sel. Statistik: pemeriksaan hitungan; target 600 pesan dan 200 per kategori. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| run_id | Skenario | Variasi kondisi jaringan | seed | n_sent | n_recv | duration_s | jumlah_baris_pesan | normal_pesan | warning_pesan | critical_pesan | pesan_per_run_600 | kategori_masing_masing_200 | pesan_tidak_diterima | dataset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| char-mqtt_qos0-dlow_llow-s1 | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 13.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_llow-s1 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 14.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_llow-s1 | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 13.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_llow-s1 | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 588 | 142.9 | 600 | 200 | 200 | 200 | True | True | 12 | Karakterisasi |
| char-coap_con-dlow_llow-s1 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 21.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lmedium-s1 | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 15.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lmedium-s1 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 15.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lmedium-s1 | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 18.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lmedium-s1 | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 552 | 143.1 | 600 | 200 | 200 | 200 | True | True | 48 | Karakterisasi |
| char-coap_con-dlow_lmedium-s1 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 52.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lhigh-s1 | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 16.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lhigh-s1 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 42.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lhigh-s1 | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 54.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lhigh-s1 | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 482 | 143.1 | 600 | 200 | 200 | 200 | True | True | 118 | Karakterisasi |
| char-coap_con-dlow_lhigh-s1 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 87.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_llow-s1 | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 13.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_llow-s1 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 13.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_llow-s1 | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_llow-s1 | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 588 | 142.5 | 600 | 200 | 200 | 200 | True | True | 12 | Karakterisasi |
| char-coap_con-dmedium_llow-s1 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 22.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lmedium-s1 | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 15.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lmedium-s1 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 16.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lmedium-s1 | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 19.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lmedium-s1 | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 549 | 142.3 | 600 | 200 | 200 | 200 | True | True | 51 | Karakterisasi |
| char-coap_con-dmedium_lmedium-s1 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 30.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lhigh-s1 | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 16.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lhigh-s1 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 44.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lhigh-s1 | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 58.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lhigh-s1 | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 483 | 142.4 | 600 | 200 | 200 | 200 | True | True | 117 | Karakterisasi |
| char-coap_con-dmedium_lhigh-s1 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 599 | 142.2 | 600 | 200 | 200 | 200 | True | True | 1 | Karakterisasi |
| char-mqtt_qos0-dhigh_llow-s1 | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 14.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_llow-s1 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_llow-s1 | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 14.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_llow-s1 | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 590 | 142.5 | 600 | 200 | 200 | 200 | True | True | 10 | Karakterisasi |
| char-coap_con-dhigh_llow-s1 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 20.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lmedium-s1 | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 15.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lmedium-s1 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 20.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lmedium-s1 | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 22.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lmedium-s1 | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 553 | 142.4 | 600 | 200 | 200 | 200 | True | True | 47 | Karakterisasi |
| char-coap_con-dhigh_lmedium-s1 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 64.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lhigh-s1 | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 16.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lhigh-s1 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 43.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lhigh-s1 | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 61.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lhigh-s1 | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 482 | 142.6 | 600 | 200 | 200 | 200 | True | True | 118 | Karakterisasi |
| char-coap_con-dhigh_lhigh-s1 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 599 | 142.3 | 600 | 200 | 200 | 200 | True | True | 1 | Karakterisasi |
| char-mqtt_qos0-dlow_llow-s2 | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_llow-s2 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 15.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_llow-s2 | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 13.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_llow-s2 | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 595 | 143.2 | 600 | 200 | 200 | 200 | True | True | 5 | Karakterisasi |
| char-coap_con-dlow_llow-s2 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lmedium-s2 | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 14.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lmedium-s2 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 25.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lmedium-s2 | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 27.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lmedium-s2 | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 550 | 143.1 | 600 | 200 | 200 | 200 | True | True | 50 | Karakterisasi |
| char-coap_con-dlow_lmedium-s2 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 50.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lhigh-s2 | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 26.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lhigh-s2 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 34.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lhigh-s2 | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 32.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lhigh-s2 | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 476 | 143.0 | 600 | 200 | 200 | 200 | True | True | 124 | Karakterisasi |
| char-coap_con-dlow_lhigh-s2 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 94.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_llow-s2 | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_llow-s2 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 14.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_llow-s2 | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 14.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_llow-s2 | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 593 | 142.1 | 600 | 200 | 200 | 200 | True | True | 7 | Karakterisasi |
| char-coap_con-dmedium_llow-s2 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 13.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lmedium-s2 | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 14.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lmedium-s2 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 23.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lmedium-s2 | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 28.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lmedium-s2 | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 548 | 142.2 | 600 | 200 | 200 | 200 | True | True | 52 | Karakterisasi |
| char-coap_con-dmedium_lmedium-s2 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 47.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lhigh-s2 | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 26.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lhigh-s2 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 34.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lhigh-s2 | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 41.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lhigh-s2 | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 479 | 142.5 | 600 | 200 | 200 | 200 | True | True | 121 | Karakterisasi |
| char-coap_con-dmedium_lhigh-s2 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 101.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_llow-s2 | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 14.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_llow-s2 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 14.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_llow-s2 | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 15.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_llow-s2 | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 596 | 142.6 | 600 | 200 | 200 | 200 | True | True | 4 | Karakterisasi |
| char-coap_con-dhigh_llow-s2 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 14.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lmedium-s2 | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lmedium-s2 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 26.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lmedium-s2 | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 29.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lmedium-s2 | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 549 | 142.5 | 600 | 200 | 200 | 200 | True | True | 51 | Karakterisasi |
| char-coap_con-dhigh_lmedium-s2 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 33.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lhigh-s2 | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 26.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lhigh-s2 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 35.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lhigh-s2 | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 33.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lhigh-s2 | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 475 | 142.9 | 600 | 200 | 200 | 200 | True | True | 125 | Karakterisasi |
| char-coap_con-dhigh_lhigh-s2 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 90.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_llow-s3 | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 14.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_llow-s3 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 13.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_llow-s3 | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_llow-s3 | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 591 | 143.4 | 600 | 200 | 200 | 200 | True | True | 9 | Karakterisasi |
| char-coap_con-dlow_llow-s3 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 19.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lmedium-s3 | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lmedium-s3 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 17.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lmedium-s3 | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 18.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lmedium-s3 | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 550 | 143.1 | 600 | 200 | 200 | 200 | True | True | 50 | Karakterisasi |
| char-coap_con-dlow_lmedium-s3 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 21.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lhigh-s3 | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 37.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lhigh-s3 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 35.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lhigh-s3 | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 44.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lhigh-s3 | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 476 | 143.2 | 600 | 200 | 200 | 200 | True | True | 124 | Karakterisasi |
| char-coap_con-dlow_lhigh-s3 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 98.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_llow-s3 | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 13.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_llow-s3 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 12.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_llow-s3 | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 13.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_llow-s3 | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 589 | 142.2 | 600 | 200 | 200 | 200 | True | True | 11 | Karakterisasi |
| char-coap_con-dmedium_llow-s3 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 18.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lmedium-s3 | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 14.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lmedium-s3 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 15.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lmedium-s3 | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 19.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lmedium-s3 | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 545 | 142.3 | 600 | 200 | 200 | 200 | True | True | 55 | Karakterisasi |
| char-coap_con-dmedium_lmedium-s3 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 28.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lhigh-s3 | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 37.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lhigh-s3 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 36.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lhigh-s3 | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 42.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lhigh-s3 | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 480 | 142.4 | 600 | 200 | 200 | 200 | True | True | 120 | Karakterisasi |
| char-coap_con-dmedium_lhigh-s3 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 96.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_llow-s3 | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_llow-s3 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 12.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_llow-s3 | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_llow-s3 | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 589 | 142.3 | 600 | 200 | 200 | 200 | True | True | 11 | Karakterisasi |
| char-coap_con-dhigh_llow-s3 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 18.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lmedium-s3 | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 14.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lmedium-s3 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 15.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lmedium-s3 | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 20.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lmedium-s3 | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 546 | 142.4 | 600 | 200 | 200 | 200 | True | True | 54 | Karakterisasi |
| char-coap_con-dhigh_lmedium-s3 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 37.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lhigh-s3 | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 600 | 37.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lhigh-s3 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 600 | 36.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lhigh-s3 | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 600 | 45.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lhigh-s3 | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 474 | 142.5 | 600 | 200 | 200 | 200 | True | True | 126 | Karakterisasi |
| char-coap_con-dhigh_lhigh-s3 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 599 | 142.5 | 600 | 200 | 200 | 200 | True | True | 1 | Karakterisasi |
| char-mqtt_qos0-dlow_llow-s4 | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 13.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_llow-s4 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_llow-s4 | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 15.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_llow-s4 | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 582 | 143.2 | 600 | 200 | 200 | 200 | True | True | 18 | Karakterisasi |
| char-coap_con-dlow_llow-s4 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 21.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lmedium-s4 | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 15.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lmedium-s4 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 18.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lmedium-s4 | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 20.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lmedium-s4 | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 521 | 143.0 | 600 | 200 | 200 | 200 | True | True | 79 | Karakterisasi |
| char-coap_con-dlow_lmedium-s4 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 81.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lhigh-s4 | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 600 | 43.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lhigh-s4 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 600 | 40.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lhigh-s4 | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 600 | 51.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lhigh-s4 | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 456 | 143.0 | 600 | 200 | 200 | 200 | True | True | 144 | Karakterisasi |
| char-coap_con-dlow_lhigh-s4 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 599 | 142.5 | 600 | 200 | 200 | 200 | True | True | 1 | Karakterisasi |
| char-mqtt_qos0-dmedium_llow-s4 | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 13.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_llow-s4 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 14.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_llow-s4 | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 15.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_llow-s4 | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 581 | 142.3 | 600 | 200 | 200 | 200 | True | True | 19 | Karakterisasi |
| char-coap_con-dmedium_llow-s4 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 17.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lmedium-s4 | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 15.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lmedium-s4 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 18.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lmedium-s4 | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 20.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lmedium-s4 | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 521 | 142.1 | 600 | 200 | 200 | 200 | True | True | 79 | Karakterisasi |
| char-coap_con-dmedium_lmedium-s4 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 35.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lhigh-s4 | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 43.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lhigh-s4 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 42.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lhigh-s4 | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 47.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lhigh-s4 | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 452 | 142.2 | 600 | 200 | 200 | 200 | True | True | 148 | Karakterisasi |
| char-coap_con-dmedium_lhigh-s4 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 94.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_llow-s4 | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_llow-s4 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 14.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_llow-s4 | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 14.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_llow-s4 | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 584 | 142.4 | 600 | 200 | 200 | 200 | True | True | 16 | Karakterisasi |
| char-coap_con-dhigh_llow-s4 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lmedium-s4 | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 15.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lmedium-s4 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 18.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lmedium-s4 | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 20.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lmedium-s4 | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 527 | 142.3 | 600 | 200 | 200 | 200 | True | True | 73 | Karakterisasi |
| char-coap_con-dhigh_lmedium-s4 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 50.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lhigh-s4 | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 600 | 44.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lhigh-s4 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 600 | 42.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lhigh-s4 | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 600 | 50.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lhigh-s4 | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 450 | 142.2 | 600 | 200 | 200 | 200 | True | True | 150 | Karakterisasi |
| char-coap_con-dhigh_lhigh-s4 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 599 | 142.4 | 600 | 200 | 200 | 200 | True | True | 1 | Karakterisasi |
| char-mqtt_qos0-dlow_llow-s5 | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 13.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_llow-s5 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_llow-s5 | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 14.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_llow-s5 | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 579 | 143.0 | 600 | 200 | 200 | 200 | True | True | 21 | Karakterisasi |
| char-coap_con-dlow_llow-s5 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 17.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lmedium-s5 | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 15.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lmedium-s5 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 19.3 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lmedium-s5 | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 23.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lmedium-s5 | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 535 | 143.0 | 600 | 200 | 200 | 200 | True | True | 65 | Karakterisasi |
| char-coap_con-dlow_lmedium-s5 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 49.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dlow_lhigh-s5 | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 43.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dlow_lhigh-s5 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 45.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dlow_lhigh-s5 | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 63.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dlow_lhigh-s5 | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 439 | 143.0 | 600 | 200 | 200 | 200 | True | True | 161 | Karakterisasi |
| char-coap_con-dlow_lhigh-s5 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 598 | 142.4 | 600 | 200 | 200 | 200 | True | True | 2 | Karakterisasi |
| char-mqtt_qos0-dmedium_llow-s5 | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 13.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_llow-s5 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 13.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_llow-s5 | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 14.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_llow-s5 | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 579 | 142.3 | 600 | 200 | 200 | 200 | True | True | 21 | Karakterisasi |
| char-coap_con-dmedium_llow-s5 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 17.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lmedium-s5 | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 15.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lmedium-s5 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 19.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lmedium-s5 | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 18.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lmedium-s5 | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 535 | 142.3 | 600 | 200 | 200 | 200 | True | True | 65 | Karakterisasi |
| char-coap_con-dmedium_lmedium-s5 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 81.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dmedium_lhigh-s5 | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 600 | 42.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dmedium_lhigh-s5 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 600 | 38.4 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dmedium_lhigh-s5 | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 600 | 60.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dmedium_lhigh-s5 | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 441 | 142.5 | 600 | 200 | 200 | 200 | True | True | 159 | Karakterisasi |
| char-coap_con-dmedium_lhigh-s5 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 598 | 142.3 | 600 | 200 | 200 | 200 | True | True | 2 | Karakterisasi |
| char-mqtt_qos0-dhigh_llow-s5 | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_llow-s5 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 13.8 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_llow-s5 | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 14.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_llow-s5 | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 578 | 142.2 | 600 | 200 | 200 | 200 | True | True | 22 | Karakterisasi |
| char-coap_con-dhigh_llow-s5 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 18.7 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lmedium-s5 | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 15.5 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lmedium-s5 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 19.2 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lmedium-s5 | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 24.1 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lmedium-s5 | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 521 | 142.3 | 600 | 200 | 200 | 200 | True | True | 79 | Karakterisasi |
| char-coap_con-dhigh_lmedium-s5 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 49.0 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos0-dhigh_lhigh-s5 | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 600 | 42.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos1-dhigh_lhigh-s5 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 600 | 47.6 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-mqtt_qos2-dhigh_lhigh-s5 | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 600 | 57.9 | 600 | 200 | 200 | 200 | True | True | 0 | Karakterisasi |
| char-coap_non-dhigh_lhigh-s5 | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 434 | 142.5 | 600 | 200 | 200 | 200 | True | True | 166 | Karakterisasi |
| char-coap_con-dhigh_lhigh-s5 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 598 | 142.4 | 600 | 200 | 200 | 200 | True | True | 2 | Karakterisasi |
| comp-mqtt_qos1-dlow_llow-s1 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 14.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_llow-s1 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 21.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_llow-s1 | Adaptif | Delay rendah × loss rendah [dlow_llow] | 1 | 600 | 600 | 20.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lmedium-s1 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 14.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lmedium-s1 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 32.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lmedium-s1 | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 1 | 600 | 600 | 90.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lhigh-s1 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 44.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lhigh-s1 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 91.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lhigh-s1 | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 600 | 600 | 98.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_llow-s1 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_llow-s1 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 26.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_llow-s1 | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 1 | 600 | 600 | 21.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lmedium-s1 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 16.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lmedium-s1 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 83.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lmedium-s1 | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 600 | 600 | 44.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lhigh-s1 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 44.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lhigh-s1 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 96.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lhigh-s1 | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 600 | 600 | 33.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_llow-s1 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_llow-s1 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 19.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_llow-s1 | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 1 | 600 | 600 | 18.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lmedium-s1 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 15.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lmedium-s1 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 44.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lmedium-s1 | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 600 | 600 | 16.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lhigh-s1 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 44.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lhigh-s1 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 99.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lhigh-s1 | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 600 | 600 | 67.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dynamic-s1 | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 1 | 600 | 600 | 31.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dynamic-s1 | CoAP CON | Kondisi berganti-ganti (dynamic) | 1 | 600 | 599 | 142.3 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dynamic-s1 | Adaptif | Kondisi berganti-ganti (dynamic) | 1 | 600 | 600 | 91.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_llow-s2 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 14.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_llow-s2 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 15.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_llow-s2 | Adaptif | Delay rendah × loss rendah [dlow_llow] | 2 | 600 | 600 | 15.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lmedium-s2 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 24.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lmedium-s2 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 85.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lmedium-s2 | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 2 | 600 | 600 | 21.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lhigh-s2 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 27.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lhigh-s2 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 102.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lhigh-s2 | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 600 | 600 | 82.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_llow-s2 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 13.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_llow-s2 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 14.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_llow-s2 | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 2 | 600 | 600 | 13.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lmedium-s2 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 26.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lmedium-s2 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 52.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lmedium-s2 | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 600 | 600 | 18.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lhigh-s2 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 34.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lhigh-s2 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 96.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lhigh-s2 | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 600 | 600 | 42.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_llow-s2 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 14.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_llow-s2 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 18.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_llow-s2 | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 2 | 600 | 600 | 13.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lmedium-s2 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 24.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lmedium-s2 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 29.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lmedium-s2 | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 600 | 600 | 14.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lhigh-s2 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 27.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lhigh-s2 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 100.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lhigh-s2 | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 600 | 600 | 76.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dynamic-s2 | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 2 | 600 | 600 | 26.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dynamic-s2 | CoAP CON | Kondisi berganti-ganti (dynamic) | 2 | 600 | 600 | 28.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dynamic-s2 | Adaptif | Kondisi berganti-ganti (dynamic) | 2 | 600 | 600 | 21.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_llow-s3 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 14.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_llow-s3 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 18.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_llow-s3 | Adaptif | Delay rendah × loss rendah [dlow_llow] | 3 | 600 | 600 | 21.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lmedium-s3 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 17.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lmedium-s3 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 47.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lmedium-s3 | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 3 | 600 | 600 | 56.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lhigh-s3 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 35.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lhigh-s3 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 102.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lhigh-s3 | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 600 | 600 | 86.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_llow-s3 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 12.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_llow-s3 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 17.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_llow-s3 | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 3 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lmedium-s3 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 15.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lmedium-s3 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 48.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lmedium-s3 | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 600 | 600 | 28.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lhigh-s3 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 34.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lhigh-s3 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 598 | 142.3 | 600 | 200 | 200 | 200 | True | True | 2 | Komparatif |
| comp-adaptive-dmedium_lhigh-s3 | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 600 | 600 | 85.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_llow-s3 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 12.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_llow-s3 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 19.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_llow-s3 | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 3 | 600 | 600 | 13.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lmedium-s3 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 15.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lmedium-s3 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 47.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lmedium-s3 | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 600 | 600 | 17.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lhigh-s3 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 600 | 36.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lhigh-s3 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 599 | 142.4 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dhigh_lhigh-s3 | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 600 | 600 | 70.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dynamic-s3 | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 3 | 600 | 600 | 41.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dynamic-s3 | CoAP CON | Kondisi berganti-ganti (dynamic) | 3 | 600 | 600 | 28.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dynamic-s3 | Adaptif | Kondisi berganti-ganti (dynamic) | 3 | 600 | 600 | 23.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_llow-s4 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 15.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_llow-s4 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 19.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_llow-s4 | Adaptif | Delay rendah × loss rendah [dlow_llow] | 4 | 600 | 600 | 19.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lmedium-s4 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 20.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lmedium-s4 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 77.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lmedium-s4 | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 4 | 600 | 600 | 26.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lhigh-s4 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 600 | 40.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lhigh-s4 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 599 | 142.3 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dlow_lhigh-s4 | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 600 | 600 | 89.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_llow-s4 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 15.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_llow-s4 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 18.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_llow-s4 | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 4 | 600 | 600 | 16.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lmedium-s4 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 19.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lmedium-s4 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 92.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lmedium-s4 | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 600 | 600 | 22.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lhigh-s4 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 40.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lhigh-s4 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 101.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lhigh-s4 | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 600 | 600 | 77.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_llow-s4 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 14.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_llow-s4 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 17.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_llow-s4 | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 4 | 600 | 600 | 18.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lmedium-s4 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 21.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lmedium-s4 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 46.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lmedium-s4 | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 600 | 600 | 20.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lhigh-s4 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 600 | 42.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lhigh-s4 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 598 | 142.4 | 600 | 200 | 200 | 200 | True | True | 2 | Komparatif |
| comp-adaptive-dhigh_lhigh-s4 | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 600 | 600 | 68.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dynamic-s4 | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 4 | 600 | 600 | 32.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dynamic-s4 | CoAP CON | Kondisi berganti-ganti (dynamic) | 4 | 600 | 600 | 103.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dynamic-s4 | Adaptif | Kondisi berganti-ganti (dynamic) | 4 | 600 | 600 | 30.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_llow-s5 | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 14.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_llow-s5 | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 15.9 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_llow-s5 | Adaptif | Delay rendah × loss rendah [dlow_llow] | 5 | 600 | 600 | 19.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lmedium-s5 | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 18.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lmedium-s5 | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 599 | 142.5 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dlow_lmedium-s5 | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 5 | 600 | 600 | 46.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dlow_lhigh-s5 | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 38.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dlow_lhigh-s5 | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 98.3 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dlow_lhigh-s5 | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 600 | 600 | 101.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_llow-s5 | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 14.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_llow-s5 | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 15.2 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_llow-s5 | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 5 | 600 | 600 | 14.8 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lmedium-s5 | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 18.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lmedium-s5 | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 45.1 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dmedium_lmedium-s5 | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 600 | 600 | 24.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dmedium_lhigh-s5 | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 600 | 47.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dmedium_lhigh-s5 | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 599 | 142.7 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dmedium_lhigh-s5 | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 600 | 600 | 82.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_llow-s5 | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 13.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_llow-s5 | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 20.4 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_llow-s5 | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 5 | 600 | 600 | 15.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lmedium-s5 | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 18.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lmedium-s5 | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 90.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dhigh_lmedium-s5 | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 600 | 600 | 22.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dhigh_lhigh-s5 | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 600 | 47.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dhigh_lhigh-s5 | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 599 | 142.3 | 600 | 200 | 200 | 200 | True | True | 1 | Komparatif |
| comp-adaptive-dhigh_lhigh-s5 | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 600 | 600 | 83.6 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-mqtt_qos1-dynamic-s5 | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 5 | 600 | 600 | 38.0 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-coap_con-dynamic-s5 | CoAP CON | Kondisi berganti-ganti (dynamic) | 5 | 600 | 600 | 28.7 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
| comp-adaptive-dynamic-s5 | Adaptif | Kondisi berganti-ganti (dynamic) | 5 | 600 | 600 | 38.5 | 600 | 200 | 200 | 200 | True | True | 0 | Komparatif |
