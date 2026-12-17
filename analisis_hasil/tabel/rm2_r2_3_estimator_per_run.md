# R2.3 Estimasi RTT berbasis ACK, loss ekuivalen per arah, clipping dan posisi terhadap rentang injeksi. Unit analisis: run. n = 1 ringkasan per run per sel. Statistik: median estimator per run; persentase observasi di luar batas dihitung dalam run. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| run_id | Variasi kondisi jaringan | seed | rtt_median_ms | loss_failure_median_pct | rtt_clip_pct | loss_clip_pct | rtt_outside_injection_pct | loss_outside_injection_pct | rentang_injeksi_RTT_ms | rentang_injeksi_loss_pct | jumlah_diagnostik |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| comp-adaptive-dhigh_lhigh-s1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 1 | 294.3685 | 100.0 | 0.0 | 82.16666666666667 | 0.0 | 97.0 | 218.6–358.8 | 15–30 | 600 |
| comp-adaptive-dhigh_lhigh-s2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 2 | 331.9525 | 100.0 | 41.02564102564102 | 69.33333333333334 | 41.02564102564102 | 90.33333333333333 | 218.6–358.8 | 15–30 | 600 |
| comp-adaptive-dhigh_lhigh-s3 | Delay tinggi × loss tinggi [dhigh_lhigh] | 3 | 304.923 | 100.0 | 11.330049261083744 | 73.66666666666667 | 11.330049261083744 | 93.66666666666667 | 218.6–358.8 | 15–30 | 600 |
| comp-adaptive-dhigh_lhigh-s4 | Delay tinggi × loss tinggi [dhigh_lhigh] | 4 | 312.85799999999995 | 100.0 | 28.000000000000004 | 80.0 | 28.000000000000004 | 96.66666666666667 | 218.6–358.8 | 15–30 | 600 |
| comp-adaptive-dhigh_lhigh-s5 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 325.38750000000005 | 100.0 | 30.081300813008134 | 69.5 | 30.081300813008134 | 91.5 | 218.6–358.8 | 15–30 | 600 |
| comp-adaptive-dhigh_llow-s1 | Delay tinggi × loss rendah [dhigh_llow] | 1 | 307.9615 | 0.0 | 23.166666666666664 | 2.833333333333333 | 23.166666666666664 | 39.5 | 218.6–358.8 | 0–5 | 600 |
| comp-adaptive-dhigh_llow-s2 | Delay tinggi × loss rendah [dhigh_llow] | 2 | 300.454 | 0.0 | 16.5 | 1.3333333333333335 | 16.5 | 21.333333333333336 | 218.6–358.8 | 0–5 | 600 |
| comp-adaptive-dhigh_llow-s3 | Delay tinggi × loss rendah [dhigh_llow] | 3 | 303.043 | 0.0 | 15.0 | 0.0 | 15.0 | 22.333333333333332 | 218.6–358.8 | 0–5 | 600 |
| comp-adaptive-dhigh_llow-s4 | Delay tinggi × loss rendah [dhigh_llow] | 4 | 302.9035 | 0.0 | 23.31081081081081 | 4.166666666666666 | 23.31081081081081 | 35.5 | 218.6–358.8 | 0–5 | 600 |
| comp-adaptive-dhigh_llow-s5 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 304.74649999999997 | 0.0 | 24.0 | 3.5000000000000004 | 24.0 | 32.33333333333333 | 218.6–358.8 | 0–5 | 600 |
| comp-adaptive-dhigh_lmedium-s1 | Delay tinggi × loss sedang [dhigh_lmedium] | 1 | 324.85249999999996 | 100.0 | 37.41496598639456 | 62.66666666666667 | 37.41496598639456 | 93.16666666666666 | 218.6–358.8 | 5–15 | 600 |
| comp-adaptive-dhigh_lmedium-s2 | Delay tinggi × loss sedang [dhigh_lmedium] | 2 | 358.2405 | 22.54 | 49.78540772532189 | 40.666666666666664 | 49.78540772532189 | 87.16666666666667 | 218.6–358.8 | 5–15 | 600 |
| comp-adaptive-dhigh_lmedium-s3 | Delay tinggi × loss sedang [dhigh_lmedium] | 3 | 324.743 | 16.334 | 42.616033755274266 | 36.333333333333336 | 42.616033755274266 | 78.16666666666666 | 218.6–358.8 | 5–15 | 600 |
| comp-adaptive-dhigh_lmedium-s4 | Delay tinggi × loss sedang [dhigh_lmedium] | 4 | 306.443 | 29.289 | 29.230769230769234 | 48.16666666666667 | 29.230769230769234 | 83.5 | 218.6–358.8 | 5–15 | 600 |
| comp-adaptive-dhigh_lmedium-s5 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 339.908 | 22.54 | 46.36174636174636 | 40.5 | 46.36174636174636 | 84.0 | 218.6–358.8 | 5–15 | 600 |
| comp-adaptive-dlow_lhigh-s1 | Delay rendah × loss tinggi [dlow_lhigh] | 1 | 37.532 | 45.228 | 0.9230769230769231 | 52.33333333333333 | 7.076923076923077 | 80.5 | 0–58.4 | 15–30 | 600 |
| comp-adaptive-dlow_lhigh-s2 | Delay rendah × loss tinggi [dlow_lhigh] | 2 | 37.925 | 29.289 | 5.177111716621254 | 47.333333333333336 | 5.994550408719346 | 75.0 | 0–58.4 | 15–30 | 600 |
| comp-adaptive-dlow_lhigh-s3 | Delay rendah × loss tinggi [dlow_lhigh] | 3 | 37.853 | 29.289 | 12.658227848101266 | 47.0 | 18.9873417721519 | 73.66666666666667 | 0–58.4 | 15–30 | 600 |
| comp-adaptive-dlow_lhigh-s4 | Delay rendah × loss tinggi [dlow_lhigh] | 4 | 36.641999999999996 | 36.754 | 5.029585798816568 | 52.33333333333333 | 8.579881656804734 | 78.5 | 0–58.4 | 15–30 | 600 |
| comp-adaptive-dlow_lhigh-s5 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 39.858 | 29.289 | 13.521126760563378 | 48.66666666666667 | 22.816901408450704 | 80.33333333333333 | 0–58.4 | 15–30 | 600 |
| comp-adaptive-dlow_llow-s1 | Delay rendah × loss rendah [dlow_llow] | 1 | 29.9135 | 0.0 | 1.5 | 0.0 | 3.166666666666667 | 34.66666666666667 | 0–58.4 | 0–5 | 600 |
| comp-adaptive-dlow_llow-s2 | Delay rendah × loss rendah [dlow_llow] | 2 | 30.2165 | 0.0 | 2.3333333333333335 | 0.0 | 2.833333333333333 | 19.666666666666664 | 0–58.4 | 0–5 | 600 |
| comp-adaptive-dlow_llow-s3 | Delay rendah × loss rendah [dlow_llow] | 3 | 30.106 | 0.0 | 1.5 | 0.0 | 2.5 | 16.5 | 0–58.4 | 0–5 | 600 |
| comp-adaptive-dlow_llow-s4 | Delay rendah × loss rendah [dlow_llow] | 4 | 31.5765 | 0.0 | 2.666666666666667 | 0.0 | 5.0 | 34.66666666666667 | 0–58.4 | 0–5 | 600 |
| comp-adaptive-dlow_llow-s5 | Delay rendah × loss rendah [dlow_llow] | 5 | 30.7205 | 0.0 | 0.0 | 0.0 | 0.33333333333333337 | 22.166666666666668 | 0–58.4 | 0–5 | 600 |
| comp-adaptive-dlow_lmedium-s1 | Delay rendah × loss sedang [dlow_lmedium] | 1 | 35.097 | 10.557 | 11.743119266055047 | 22.0 | 15.229357798165138 | 66.5 | 0–58.4 | 5–15 | 600 |
| comp-adaptive-dlow_lmedium-s2 | Delay rendah × loss sedang [dlow_lmedium] | 2 | 36.745000000000005 | 5.132 | 19.384057971014492 | 13.333333333333334 | 23.91304347826087 | 65.66666666666666 | 0–58.4 | 5–15 | 600 |
| comp-adaptive-dlow_lmedium-s3 | Delay rendah × loss sedang [dlow_lmedium] | 3 | 34.711 | 5.132 | 10.26086956521739 | 6.333333333333334 | 12.695652173913045 | 57.666666666666664 | 0–58.4 | 5–15 | 600 |
| comp-adaptive-dlow_lmedium-s4 | Delay rendah × loss sedang [dlow_lmedium] | 4 | 33.291 | 5.132 | 17.636022514071296 | 19.833333333333332 | 22.88930581613508 | 74.16666666666667 | 0–58.4 | 5–15 | 600 |
| comp-adaptive-dlow_lmedium-s5 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 34.517 | 5.132 | 15.398230088495577 | 14.166666666666666 | 21.415929203539825 | 67.0 | 0–58.4 | 5–15 | 600 |
| comp-adaptive-dmedium_lhigh-s1 | Delay sedang × loss tinggi [dmedium_lhigh] | 1 | 186.277 | 100.0 | 29.84293193717277 | 77.5 | 43.455497382198956 | 94.5 | 58.4–218.6 | 15–30 | 600 |
| comp-adaptive-dmedium_lhigh-s2 | Delay sedang × loss tinggi [dmedium_lhigh] | 2 | 161.256 | 100.0 | 23.18840579710145 | 64.5 | 26.44927536231884 | 90.16666666666666 | 58.4–218.6 | 15–30 | 600 |
| comp-adaptive-dmedium_lhigh-s3 | Delay sedang × loss tinggi [dmedium_lhigh] | 3 | 170.4305 | 100.0 | 20.098039215686274 | 75.16666666666667 | 24.019607843137255 | 92.16666666666666 | 58.4–218.6 | 15–30 | 600 |
| comp-adaptive-dmedium_lhigh-s4 | Delay sedang × loss tinggi [dmedium_lhigh] | 4 | 170.037 | 100.0 | 21.025641025641026 | 78.16666666666666 | 26.153846153846157 | 95.33333333333334 | 58.4–218.6 | 15–30 | 600 |
| comp-adaptive-dmedium_lhigh-s5 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 181.239 | 100.0 | 37.591240875912405 | 71.0 | 41.24087591240876 | 93.0 | 58.4–218.6 | 15–30 | 600 |
| comp-adaptive-dmedium_llow-s1 | Delay sedang × loss rendah [dmedium_llow] | 1 | 155.84249999999997 | 0.0 | 15.551839464882944 | 1.3333333333333335 | 22.073578595317723 | 38.166666666666664 | 58.4–218.6 | 0–5 | 600 |
| comp-adaptive-dmedium_llow-s2 | Delay sedang × loss rendah [dmedium_llow] | 2 | 154.121 | 0.0 | 12.166666666666668 | 0.0 | 18.0 | 20.0 | 58.4–218.6 | 0–5 | 600 |
| comp-adaptive-dmedium_llow-s3 | Delay sedang × loss rendah [dmedium_llow] | 3 | 156.781 | 0.0 | 6.5 | 0.0 | 9.333333333333334 | 17.833333333333336 | 58.4–218.6 | 0–5 | 600 |
| comp-adaptive-dmedium_llow-s4 | Delay sedang × loss rendah [dmedium_llow] | 4 | 155.54950000000002 | 0.0 | 18.91891891891892 | 4.166666666666666 | 26.182432432432435 | 37.5 | 58.4–218.6 | 0–5 | 600 |
| comp-adaptive-dmedium_llow-s5 | Delay sedang × loss rendah [dmedium_llow] | 5 | 155.923 | 0.0 | 8.877721943048575 | 1.8333333333333333 | 13.400335008375208 | 29.833333333333336 | 58.4–218.6 | 0–5 | 600 |
| comp-adaptive-dmedium_lmedium-s1 | Delay sedang × loss sedang [dmedium_lmedium] | 1 | 245.1345 | 36.754 | 42.57425742574257 | 52.5 | 53.71287128712871 | 82.0 | 58.4–218.6 | 5–15 | 600 |
| comp-adaptive-dmedium_lmedium-s2 | Delay sedang × loss sedang [dmedium_lmedium] | 2 | 168.376 | 10.557 | 32.98538622129436 | 35.0 | 40.292275574112736 | 78.5 | 58.4–218.6 | 5–15 | 600 |
| comp-adaptive-dmedium_lmedium-s3 | Delay sedang × loss sedang [dmedium_lmedium] | 3 | 175.358 | 10.557 | 38.522954091816366 | 30.666666666666664 | 43.91217564870259 | 80.5 | 58.4–218.6 | 5–15 | 600 |
| comp-adaptive-dmedium_lmedium-s4 | Delay sedang × loss sedang [dmedium_lmedium] | 4 | 173.573 | 29.289 | 38.04627249357326 | 49.0 | 41.90231362467866 | 83.0 | 58.4–218.6 | 5–15 | 600 |
| comp-adaptive-dmedium_lmedium-s5 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 170.611 | 10.557 | 34.883720930232556 | 34.333333333333336 | 41.014799154334035 | 77.0 | 58.4–218.6 | 5–15 | 600 |
| comp-adaptive-dynamic-s1 | Kondisi berganti-ganti (dynamic) | 1 | 245.01 | 10.557 | 21.792260692464357 | 27.333333333333332 | 21.792260692464357 | 27.333333333333332 | 0–358.8 | 0–30 | 600 |
| comp-adaptive-dynamic-s2 | Kondisi berganti-ganti (dynamic) | 2 | 339.303 | 29.289 | 40.54054054054054 | 44.83333333333333 | 40.54054054054054 | 44.83333333333333 | 0–358.8 | 0–30 | 600 |
| comp-adaptive-dynamic-s3 | Kondisi berganti-ganti (dynamic) | 3 | 211.7145 | 16.334 | 22.171945701357465 | 35.66666666666667 | 22.171945701357465 | 35.66666666666667 | 0–358.8 | 0–30 | 600 |
| comp-adaptive-dynamic-s4 | Kondisi berganti-ganti (dynamic) | 4 | 43.699 | 10.557 | 11.777301927194861 | 29.166666666666668 | 11.777301927194861 | 29.166666666666668 | 0–358.8 | 0–30 | 600 |
| comp-adaptive-dynamic-s5 | Kondisi berganti-ganti (dynamic) | 5 | 192.442 | 10.557 | 16.627634660421545 | 38.666666666666664 | 16.627634660421545 | 38.666666666666664 | 0–358.8 | 0–30 | 600 |
