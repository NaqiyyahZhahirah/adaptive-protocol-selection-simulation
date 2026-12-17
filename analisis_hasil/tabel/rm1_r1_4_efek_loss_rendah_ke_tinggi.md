# R1.4 Selisih median dan P95 saat loss tinggi dikurangi loss rendah. Unit analisis: pasangan seed. n = maksimal 5 per konfigurasi-delay per sel. Statistik: rata-rata ± SD sampel selisih; selisih absolut dalam ms. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Skenario | level_delay | metric | mean_run_loss_rendah_ms | mean_run_loss_tinggi_ms | selisih_loss_tinggi_minus_rendah_mean_ms | sd_sampel_ms | n_pasangan_seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MQTT QoS 0 | low | latency_median | 18.347 | 2212.108 | 2193.761 | 310.5984704848046 | 5 |
| MQTT QoS 0 | low | latency_p95 | 1402.7384999999979 | 17868.613999999994 | 16465.8755 | 10094.760426456625 | 5 |
| MQTT QoS 0 | medium | latency_median | 85.41400000000002 | 2295.5080000000003 | 2210.094 | 312.4654071133316 | 5 |
| MQTT QoS 0 | medium | latency_p95 | 1676.6332999999988 | 17932.470199999996 | 16255.836899999995 | 10239.1673141924 | 5 |
| MQTT QoS 0 | high | latency_median | 154.456 | 2345.8570000000004 | 2191.4010000000003 | 318.90375627687433 | 5 |
| MQTT QoS 0 | high | latency_p95 | 1720.0546999999983 | 17994.722499999996 | 16274.6678 | 10224.991783151065 | 5 |
| MQTT QoS 1 | low | latency_median | 18.471999999999998 | 2126.553 | 2108.0809999999997 | 446.4123575154477 | 5 |
| MQTT QoS 1 | low | latency_p95 | 1537.3233999999977 | 15483.743899999998 | 13946.420500000002 | 8410.34776943786 | 5 |
| MQTT QoS 1 | medium | latency_median | 84.99300000000001 | 2536.373 | 2451.38 | 176.61531303938517 | 5 |
| MQTT QoS 1 | medium | latency_p95 | 1578.299599999999 | 13813.390099999999 | 12235.0905 | 8728.928459392027 | 5 |
| MQTT QoS 1 | high | latency_median | 158.708 | 2619.131 | 2460.423 | 555.2101755709275 | 5 |
| MQTT QoS 1 | high | latency_p95 | 1853.4511999999982 | 18559.8641 | 16706.412900000003 | 9885.928948409939 | 5 |
| MQTT QoS 2 | low | latency_median | 449.582 | 11006.075 | 10556.492999999999 | 3159.8066402463614 | 5 |
| MQTT QoS 2 | low | latency_p95 | 3123.525599999998 | 32244.114299999994 | 29120.588699999993 | 8469.320221978009 | 5 |
| MQTT QoS 2 | medium | latency_median | 659.144 | 11232.451000000001 | 10573.306999999999 | 3660.2084383655656 | 5 |
| MQTT QoS 2 | medium | latency_p95 | 3533.4262999999983 | 30807.009599999998 | 27273.5833 | 7572.962057286025 | 5 |
| MQTT QoS 2 | high | latency_median | 928.7700000000001 | 12330.486 | 11401.715999999999 | 3435.9728273507194 | 5 |
| MQTT QoS 2 | high | latency_p95 | 3322.0810999999985 | 31425.880899999996 | 28103.799799999997 | 7751.534436777626 | 5 |
| CoAP NON | low | latency_median | 18.636000000000003 | 17.449 | -1.186999999999999 | 0.7407985556141433 | 5 |
| CoAP NON | low | latency_p95 | 31.213 | 36.0757 | 4.8627 | 2.1408954201455024 | 5 |
| CoAP NON | medium | latency_median | 70.103 | 70.963 | 0.8599999999999965 | 4.4228511731687306 | 5 |
| CoAP NON | medium | latency_p95 | 113.98989999999999 | 114.52849999999998 | 0.5385999999999967 | 1.7294535047233834 | 5 |
| CoAP NON | high | latency_median | 147.039 | 146.39600000000002 | -0.642999999999995 | 2.4879600077171666 | 5 |
| CoAP NON | high | latency_p95 | 184.3867 | 185.40709999999999 | 1.020399999999995 | 2.5529196863591204 | 5 |
| CoAP CON | low | latency_median | 18.956 | 21.660999999999994 | 2.704999999999999 | 1.4246578536617138 | 5 |
| CoAP CON | low | latency_p95 | 39.75829999999996 | 4961.980999999999 | 4922.2227 | 1868.544181057695 | 5 |
| CoAP CON | medium | latency_median | 75.3 | 92.851 | 17.551 | 8.18530191868326 | 5 |
| CoAP CON | medium | latency_p95 | 124.32279999999996 | 4672.8117 | 4548.488899999999 | 2318.1305678477047 | 5 |
| CoAP CON | high | latency_median | 148.95 | 162.136 | 13.186000000000007 | 4.220795837279985 | 5 |
| CoAP CON | high | latency_p95 | 195.43869999999995 | 5559.805200000001 | 5364.366500000001 | 2320.0451377929326 | 5 |
