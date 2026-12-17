# Distribusi keputusan protokol adaptif per kategori operasional dan kondisi. Unit analisis: run. n = 3–5 per sel. Statistik: rata-rata ± SD | rata-rata [CI 95%]. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | Kategori kritikalitas operasional | Protokol terpilih | Jumlah seed | Persentase rata-rata per run (%) | SD sampel (%) | CI 95% bawah (%) | CI 95% atas (%) | Skenario |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Delay tinggi × loss tinggi [dhigh_lhigh] | critical | CoAP CON | 5 | 1.0 | 0.0 | 1.0 | 1.0 | adaptive |
| Delay tinggi × loss tinggi [dhigh_lhigh] | critical | MQTT QoS 1 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | adaptive |
| Delay tinggi × loss tinggi [dhigh_lhigh] | normal | CoAP CON | 5 | 43.2 | 9.018037480516481 | 32.00262752599049 | 54.397372474009515 | adaptive |
| Delay tinggi × loss tinggi [dhigh_lhigh] | normal | MQTT QoS 1 | 5 | 56.8 | 9.018037480516478 | 45.602627525990485 | 67.99737247400951 | adaptive |
| Delay tinggi × loss tinggi [dhigh_lhigh] | warning | CoAP CON | 5 | 29.5 | 2.6220221204253784 | 26.244329530573907 | 32.75567046942609 | adaptive |
| Delay tinggi × loss tinggi [dhigh_lhigh] | warning | MQTT QoS 1 | 5 | 70.5 | 2.622022120425379 | 67.2443295305739 | 73.7556704694261 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | critical | CoAP CON | 5 | 1.0 | 0.0 | 1.0 | 1.0 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | critical | MQTT QoS 1 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | normal | CoAP CON | 5 | 93.6 | 7.749193506423748 | 83.97810540795922 | 103.22189459204077 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | normal | MQTT QoS 1 | 4 | 8.0 | 7.937253933193772 | -4.629942226897752 | 20.629942226897754 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | warning | CoAP CON | 5 | 68.9 | 7.144928271158501 | 60.028399795954215 | 77.7716002040458 | adaptive |
| Delay tinggi × loss rendah [dhigh_llow] | warning | MQTT QoS 1 | 5 | 31.1 | 7.1449282711585 | 22.22839979595421 | 39.97160020404579 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | critical | CoAP CON | 5 | 1.0 | 0.0 | 1.0 | 1.0 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | critical | MQTT QoS 1 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | normal | CoAP CON | 5 | 61.3 | 13.966925216381737 | 43.95777179321445 | 78.64222820678555 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | normal | MQTT QoS 1 | 5 | 38.7 | 13.966925216381737 | 21.35777179321445 | 56.04222820678555 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | warning | CoAP CON | 5 | 35.6 | 5.770615218501404 | 28.434834835700045 | 42.76516516429996 | adaptive |
| Delay tinggi × loss sedang [dhigh_lmedium] | warning | MQTT QoS 1 | 5 | 64.4 | 5.770615218501404 | 57.23483483570005 | 71.56516516429996 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | critical | CoAP CON | 5 | 13.9 | 1.8165902124584947 | 11.644405333700956 | 16.155594666299045 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | critical | MQTT QoS 1 | 5 | 86.1 | 1.816590212458495 | 83.84440533370095 | 88.35559466629904 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | normal | CoAP CON | 5 | 86.2 | 0.6708203932499369 | 85.36706646844067 | 87.03293353155934 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | normal | MQTT QoS 1 | 5 | 13.8 | 0.6708203932499359 | 12.967066468440663 | 14.632933531559338 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | warning | CoAP CON | 5 | 73.2 | 1.680773631397161 | 71.11304389276394 | 75.28695610723607 | adaptive |
| Delay rendah × loss tinggi [dlow_lhigh] | warning | MQTT QoS 1 | 5 | 26.8 | 1.6807736313971604 | 24.713043892763938 | 28.886956107236063 | adaptive |
| Delay rendah × loss rendah [dlow_llow] | critical | CoAP CON | 5 | 82.3 | 7.815049583975779 | 72.59633428739996 | 92.00366571260004 | adaptive |
| Delay rendah × loss rendah [dlow_llow] | critical | MQTT QoS 1 | 5 | 17.7 | 7.815049583975778 | 7.996334287399952 | 27.403665712600045 | adaptive |
| Delay rendah × loss rendah [dlow_llow] | normal | CoAP CON | 5 | 100.0 | 0.0 | 100.0 | 100.0 | adaptive |
| Delay rendah × loss rendah [dlow_llow] | warning | CoAP CON | 5 | 98.7 | 1.036822067666386 | 97.41261536603547 | 99.98738463396454 | adaptive |
| Delay rendah × loss rendah [dlow_llow] | warning | MQTT QoS 1 | 4 | 1.625 | 0.8539125638299665 | 0.26623455810175534 | 2.9837654418982447 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | critical | CoAP CON | 5 | 36.5 | 9.740379869389079 | 24.405720987350875 | 48.594279012649125 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | critical | MQTT QoS 1 | 5 | 63.5 | 9.740379869389079 | 51.405720987350875 | 75.59427901264912 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | normal | CoAP CON | 5 | 96.6 | 3.664014192112252 | 92.05052548874656 | 101.14947451125343 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | normal | MQTT QoS 1 | 3 | 5.666666666666667 | 2.753785273643051 | -1.1741151815679656 | 12.507448514901299 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | warning | CoAP CON | 5 | 86.1 | 4.979959839195494 | 79.91656315517034 | 92.28343684482965 | adaptive |
| Delay rendah × loss sedang [dlow_lmedium] | warning | MQTT QoS 1 | 5 | 13.9 | 4.979959839195493 | 7.7165631551703395 | 20.083436844829663 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | critical | CoAP CON | 5 | 1.2 | 0.4472135954999579 | 0.6447109789604403 | 1.7552890210395597 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | critical | MQTT QoS 1 | 5 | 98.8 | 0.4472135954999579 | 98.24471097896044 | 99.35528902103955 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | normal | CoAP CON | 5 | 43.3 | 11.23943948780365 | 29.34439262800442 | 57.25560737199557 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | normal | MQTT QoS 1 | 5 | 56.7 | 11.23943948780365 | 42.74439262800443 | 70.65560737199557 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | warning | CoAP CON | 5 | 31.0 | 2.7838821814150125 | 27.54335372009601 | 34.456646279903985 | adaptive |
| Delay sedang × loss tinggi [dmedium_lhigh] | warning | MQTT QoS 1 | 5 | 69.0 | 2.7838821814150108 | 65.54335372009601 | 72.45664627990399 | adaptive |
| Delay sedang × loss rendah [dmedium_llow] | critical | CoAP CON | 5 | 1.0 | 0.0 | 1.0 | 1.0 | adaptive |
| Delay sedang × loss rendah [dmedium_llow] | critical | MQTT QoS 1 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | adaptive |
| Delay sedang × loss rendah [dmedium_llow] | normal | CoAP CON | 5 | 100.0 | 0.0 | 100.0 | 100.0 | adaptive |
| Delay sedang × loss rendah [dmedium_llow] | warning | CoAP CON | 5 | 74.8 | 5.155094567512802 | 68.39910466818354 | 81.20089533181645 | adaptive |
| Delay sedang × loss rendah [dmedium_llow] | warning | MQTT QoS 1 | 5 | 25.2 | 5.155094567512801 | 18.79910466818354 | 31.60089533181646 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | critical | CoAP CON | 5 | 1.1 | 0.22360679774997896 | 0.8223554894802203 | 1.3776445105197799 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | critical | MQTT QoS 1 | 5 | 98.9 | 0.22360679774997896 | 98.62235548948023 | 99.17764451051978 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | normal | CoAP CON | 5 | 65.4 | 7.153670386591768 | 56.517545025952586 | 74.28245497404743 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | normal | MQTT QoS 1 | 5 | 34.6 | 7.153670386591767 | 25.717545025952585 | 43.482454974047414 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | warning | CoAP CON | 5 | 44.5 | 4.6097722286464435 | 38.77621178377017 | 50.22378821622983 | adaptive |
| Delay sedang × loss sedang [dmedium_lmedium] | warning | MQTT QoS 1 | 5 | 55.5 | 4.6097722286464435 | 49.77621178377017 | 61.22378821622983 | adaptive |
| Kondisi berganti-ganti (dynamic) | critical | CoAP CON | 5 | 7.7 | 7.172865536171719 | -1.2062889002209802 | 16.60628890022098 | adaptive |
| Kondisi berganti-ganti (dynamic) | critical | MQTT QoS 1 | 5 | 92.3 | 7.172865536171719 | 83.39371109977901 | 101.20628890022098 | adaptive |
| Kondisi berganti-ganti (dynamic) | normal | CoAP CON | 5 | 77.5 | 12.644168616401794 | 61.80019104179596 | 93.19980895820404 | adaptive |
| Kondisi berganti-ganti (dynamic) | normal | MQTT QoS 1 | 5 | 22.5 | 12.644168616401792 | 6.800191041795964 | 38.19980895820404 | adaptive |
| Kondisi berganti-ganti (dynamic) | warning | CoAP CON | 5 | 50.8 | 11.793006402101206 | 36.1570485199244 | 65.44295148007559 | adaptive |
| Kondisi berganti-ganti (dynamic) | warning | MQTT QoS 1 | 5 | 49.2 | 11.793006402101206 | 34.55704851992441 | 63.8429514800756 | adaptive |
