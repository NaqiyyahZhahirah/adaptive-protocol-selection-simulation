# R2.1 Persentase CoAP CON dan MQTT QoS 1 per kategori dan kondisi. Unit analisis: run. n = 5 per sel. Statistik: rata-rata ± SD sampel; CI 95% distribusi-t. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Variasi kondisi jaringan | Kategori kritikalitas operasional | protocol | Jumlah run | Jumlah seed | persen_n | persen_mean | persen_sd | persen_ci_low | persen_ci_high | Skenario |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Critical | CoAP CON | 5 | 5 | 5 | 1.0 | 0.0 | 1.0 | 1.0 | Adaptif |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | Adaptif |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Normal | CoAP CON | 5 | 5 | 5 | 43.2 | 9.01803748051648 | 32.00262752599049 | 54.397372474009515 | Adaptif |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 56.8 | 9.01803748051648 | 45.602627525990485 | 67.99737247400951 | Adaptif |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Warning | CoAP CON | 5 | 5 | 5 | 29.5 | 2.622022120425379 | 26.244329530573907 | 32.75567046942609 | Adaptif |
| Delay tinggi × loss tinggi [dhigh_lhigh] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 70.5 | 2.622022120425379 | 67.2443295305739 | 73.7556704694261 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Critical | CoAP CON | 5 | 5 | 5 | 1.0 | 0.0 | 1.0 | 1.0 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Normal | CoAP CON | 5 | 5 | 5 | 93.6 | 7.749193506423748 | 83.97810540795922 | 103.22189459204077 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 6.4 | 7.749193506423749 | -3.221894592040776 | 16.021894592040777 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Warning | CoAP CON | 5 | 5 | 5 | 68.9 | 7.144928271158501 | 60.028399795954215 | 77.7716002040458 | Adaptif |
| Delay tinggi × loss rendah [dhigh_llow] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 31.1 | 7.1449282711585 | 22.22839979595421 | 39.97160020404579 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Critical | CoAP CON | 5 | 5 | 5 | 1.0 | 0.0 | 1.0 | 1.0 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Normal | CoAP CON | 5 | 5 | 5 | 61.3 | 13.966925216381737 | 43.95777179321445 | 78.64222820678555 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 38.7 | 13.966925216381737 | 21.35777179321445 | 56.04222820678555 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Warning | CoAP CON | 5 | 5 | 5 | 35.6 | 5.770615218501404 | 28.434834835700045 | 42.76516516429996 | Adaptif |
| Delay tinggi × loss sedang [dhigh_lmedium] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 64.4 | 5.770615218501404 | 57.23483483570005 | 71.56516516429996 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Critical | CoAP CON | 5 | 5 | 5 | 13.9 | 1.816590212458495 | 11.644405333700956 | 16.155594666299045 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 86.1 | 1.816590212458495 | 83.84440533370095 | 88.35559466629904 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Normal | CoAP CON | 5 | 5 | 5 | 86.2 | 0.6708203932499369 | 85.36706646844067 | 87.03293353155934 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 13.8 | 0.6708203932499369 | 12.967066468440661 | 14.63293353155934 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Warning | CoAP CON | 5 | 5 | 5 | 73.2 | 1.680773631397161 | 71.11304389276394 | 75.28695610723607 | Adaptif |
| Delay rendah × loss tinggi [dlow_lhigh] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 26.8 | 1.680773631397161 | 24.713043892763938 | 28.886956107236063 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Critical | CoAP CON | 5 | 5 | 5 | 82.3 | 7.815049583975779 | 72.59633428739996 | 92.00366571260004 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 17.7 | 7.815049583975779 | 7.996334287399952 | 27.403665712600045 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Normal | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 0.0 | 0.0 | 0.0 | 0.0 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Warning | CoAP CON | 5 | 5 | 5 | 98.7 | 1.036822067666386 | 97.41261536603547 | 99.98738463396454 | Adaptif |
| Delay rendah × loss rendah [dlow_llow] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 1.3 | 1.0368220676663862 | 0.012615366035458875 | 2.5873846339645414 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Critical | CoAP CON | 5 | 5 | 5 | 36.5 | 9.740379869389079 | 24.405720987350875 | 48.594279012649125 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 63.5 | 9.740379869389079 | 51.405720987350875 | 75.59427901264912 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Normal | CoAP CON | 5 | 5 | 5 | 96.6 | 3.664014192112252 | 92.05052548874656 | 101.14947451125343 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 3.4 | 3.664014192112252 | -1.1494745112534424 | 7.949474511253442 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Warning | CoAP CON | 5 | 5 | 5 | 86.1 | 4.979959839195494 | 79.91656315517034 | 92.28343684482965 | Adaptif |
| Delay rendah × loss sedang [dlow_lmedium] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 13.9 | 4.979959839195493 | 7.7165631551703395 | 20.083436844829663 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Critical | CoAP CON | 5 | 5 | 5 | 1.2 | 0.4472135954999579 | 0.6447109789604403 | 1.7552890210395597 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 98.8 | 0.4472135954999579 | 98.24471097896044 | 99.35528902103955 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Normal | CoAP CON | 5 | 5 | 5 | 43.3 | 11.23943948780365 | 29.34439262800442 | 57.25560737199557 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 56.7 | 11.23943948780365 | 42.74439262800443 | 70.65560737199557 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Warning | CoAP CON | 5 | 5 | 5 | 31.0 | 2.7838821814150108 | 27.543353720096015 | 34.456646279903985 | Adaptif |
| Delay sedang × loss tinggi [dmedium_lhigh] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 69.0 | 2.7838821814150108 | 65.54335372009601 | 72.45664627990399 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Critical | CoAP CON | 5 | 5 | 5 | 1.0 | 0.0 | 1.0 | 1.0 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 99.0 | 0.0 | 99.0 | 99.0 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Normal | CoAP CON | 5 | 5 | 5 | 100.0 | 0.0 | 100.0 | 100.0 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 0.0 | 0.0 | 0.0 | 0.0 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Warning | CoAP CON | 5 | 5 | 5 | 74.8 | 5.155094567512802 | 68.39910466818354 | 81.20089533181645 | Adaptif |
| Delay sedang × loss rendah [dmedium_llow] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 25.2 | 5.155094567512801 | 18.79910466818354 | 31.60089533181646 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Critical | CoAP CON | 5 | 5 | 5 | 1.1 | 0.22360679774997896 | 0.8223554894802203 | 1.3776445105197799 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Critical | MQTT QoS 1 | 5 | 5 | 5 | 98.9 | 0.22360679774997896 | 98.62235548948023 | 99.17764451051978 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Normal | CoAP CON | 5 | 5 | 5 | 65.4 | 7.153670386591767 | 56.517545025952586 | 74.28245497404743 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Normal | MQTT QoS 1 | 5 | 5 | 5 | 34.6 | 7.153670386591767 | 25.717545025952585 | 43.482454974047414 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Warning | CoAP CON | 5 | 5 | 5 | 44.5 | 4.6097722286464435 | 38.77621178377017 | 50.22378821622983 | Adaptif |
| Delay sedang × loss sedang [dmedium_lmedium] | Warning | MQTT QoS 1 | 5 | 5 | 5 | 55.5 | 4.6097722286464435 | 49.77621178377017 | 61.22378821622983 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Critical | CoAP CON | 5 | 5 | 5 | 7.7 | 7.172865536171719 | -1.2062889002209802 | 16.60628890022098 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Critical | MQTT QoS 1 | 5 | 5 | 5 | 92.3 | 7.172865536171719 | 83.39371109977901 | 101.20628890022098 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Normal | CoAP CON | 5 | 5 | 5 | 77.5 | 12.644168616401792 | 61.80019104179596 | 93.19980895820403 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Normal | MQTT QoS 1 | 5 | 5 | 5 | 22.5 | 12.644168616401792 | 6.800191041795964 | 38.19980895820404 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Warning | CoAP CON | 5 | 5 | 5 | 50.8 | 11.793006402101202 | 36.1570485199244 | 65.44295148007559 | Adaptif |
| Kondisi berganti-ganti (dynamic) | Warning | MQTT QoS 1 | 5 | 5 | 5 | 49.2 | 11.793006402101202 | 34.55704851992441 | 63.8429514800756 | Adaptif |
