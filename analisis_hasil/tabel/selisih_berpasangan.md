# Adaptif dibanding pembanding per kondisi dan seed; PDR positif berarti lebih tinggi, latensi dan overhead negatif berarti lebih rendah. Unit analisis: pasangan seed. n = 1–5 pasangan valid per sel. Statistik: rata-rata ± SD | rata-rata [CI 95%]. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| Pembanding | Variasi kondisi jaringan | Metrik | Jumlah pasangan seed | Persentase perubahan relatif (Δ) rata-rata (%) | SD sampel Δ (%) | CI 95% bawah Δ (%) | CI 95% atas Δ (%) | n/N seed membaik | Arah pembacaan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Keandalan (PDR) | 5 | 0.13366759537914458 | 0.13987641558512268 | -0.04001191405069049 | 0.30734710480897964 | 3/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Keandalan (PDR) | 5 | 0.03338898163606105 | 0.07466003263772465 | -0.05931369299491983 | 0.12609165626704194 | 1/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Keandalan (PDR) | 5 | 0.03338898163606105 | 0.07466003263772465 | -0.05931369299491983 | 0.12609165626704194 | 1/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Keandalan (PDR) | 5 | 0.10027861374308351 | 0.14953860085399195 | -0.08539808327908131 | 0.2859553107652483 | 2/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Keandalan (PDR) | 5 | 0.03338898163606105 | 0.07466003263772465 | -0.05931369299491983 | 0.12609165626704194 | 1/5 | PDR positif = lebih tinggi |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Pesan tidak diterima | 3 | -100.0 | 0.0 | -100.0 | -100.0 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Pesan tidak diterima | 1 | -100.0 |  |  |  | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Pesan tidak diterima | 1 | -100.0 |  |  |  | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Pesan tidak diterima | 2 | -100.0 | 0.0 | -100.0 | -100.0 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Pesan tidak diterima | 1 | -100.0 |  |  |  | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Median latensi | 5 | 751.8136092076867 | 176.80548688627323 | 532.2806014561131 | 971.3466169592602 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | Median latensi | 5 | 1.798814938384605 | 1.044831588949833 | 0.5014851701995613 | 3.096144706569649 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | Median latensi | 5 | 89.74430814399497 | 160.3480130757211 | -109.35404687563471 | 288.84266316362465 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Median latensi | 5 | 1923.3264435401852 | 748.8269263176753 | 993.5350082459433 | 2853.117878834427 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | Median latensi | 5 | -22.70674104249958 | 5.173812022677822 | -29.130877164532443 | -16.282604920466717 | 5/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Median latensi | 5 | -1.5137021451549337 | 22.5703802954864 | -29.538530783828087 | 26.51112649351822 | 4/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Median latensi | 5 | 1506.4961504365629 | 548.1490084332418 | 825.8792610139137 | 2187.113039859212 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | Median latensi | 5 | 10.93500283225841 | 3.0608071203049545 | 7.134508825530004 | 14.735496838986817 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | Median latensi | 5 | 122.89032227379603 | 175.02299552475526 | -94.42943012707151 | 340.2100746746636 | 0/5 | negatif = lebih rendah |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Median latensi | 5 | 80.59071582570421 | 60.19467089838091 | 5.84916008746066 | 155.33227156394776 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Mean latensi | 5 | 188.87135063563719 | 59.910665385788164 | 114.48243431767146 | 263.2602669536029 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | Mean latensi | 5 | 5.856972303738628 | 12.752794794628986 | -9.977713869232579 | 21.691658476709833 | 2/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | Mean latensi | 5 | 59.508058201275574 | 51.03550165286962 | -3.860886831361455 | 122.8770032339126 | 1/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Mean latensi | 5 | 117.35297569619365 | 81.67388792162271 | 15.941449470585283 | 218.76450192180204 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | Mean latensi | 5 | 12.242664805719977 | 43.70151976102337 | -42.01993894833321 | 66.50526855977317 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Mean latensi | 5 | 36.4171168467509 | 54.784479038273695 | -31.606798435422448 | 104.44103212892425 | 2/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Mean latensi | 5 | 211.6645406869274 | 119.58501242257915 | 63.18013603706069 | 360.1489453367941 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | Mean latensi | 5 | 1.0165422107270765 | 25.20465733260412 | -30.279173386230035 | 32.31225780768419 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | Mean latensi | 5 | 57.18506688297879 | 20.64041895475003 | 31.55660175902306 | 82.81353200693451 | 0/5 | negatif = lebih rendah |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Mean latensi | 5 | 259.59071377194505 | 346.40114373454486 | -170.5231153398475 | 689.7045428837375 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | P95 latensi | 5 | 227.57983740290382 | 145.7341159009509 | 46.627032378638006 | 408.53264242716966 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | P95 latensi | 5 | 261.8167892441394 | 128.90131428352123 | 101.76466797714215 | 421.8689105111366 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | P95 latensi | 5 | 7.662204521582423 | 28.92193790191656 | -28.24912452951235 | 43.5735335726772 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | P95 latensi | 5 | 115.73169216582528 | 148.51162121997478 | -68.66984121789196 | 300.13322554954254 | 1/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | P95 latensi | 5 | 46.199026421954656 | 108.23857277121822 | -88.1969126050255 | 180.59496544893483 | 2/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | P95 latensi | 5 | -6.537976900130422 | 9.321904528389629 | -18.112650147724487 | 5.036696347463641 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | P95 latensi | 5 | 228.2384602565964 | 153.75367630770677 | 37.328055793841486 | 419.1488647193513 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | P95 latensi | 5 | 214.79886406803107 | 286.5092245648568 | -140.94932522742985 | 570.547053363492 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | P95 latensi | 5 | -3.6651801499472016 | 13.209359088701621 | -20.066765769733717 | 12.736405469839315 | 3/5 | negatif = lebih rendah |
| CoAP CON | Kondisi berganti-ganti (dynamic) | P95 latensi | 5 | 265.0067625256864 | 425.7820964728177 | -263.6715377443342 | 793.6850627957069 | 2/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Overhead komunikasi terhitung | 5 | -1.2436995961710031 | 2.1373986925148802 | -3.897630602474532 | 1.4102314101325257 | 4/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | Overhead komunikasi terhitung | 5 | 7.023313945818446 | 1.9701268424600615 | 4.577078373640924 | 9.469549517995969 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | Overhead komunikasi terhitung | 5 | 3.438504347965252 | 2.178917245912372 | 0.733021248650557 | 6.143987447279947 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Overhead komunikasi terhitung | 5 | -0.7823478658288272 | 1.6936476949648738 | -2.885289234307505 | 1.320593502649851 | 4/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | Overhead komunikasi terhitung | 5 | 0.719793078435106 | 1.6875282520718287 | -1.3755499981142143 | 2.8151361549844265 | 1/5 | negatif = lebih rendah |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Overhead komunikasi terhitung | 5 | 0.9399675647238903 | 2.407383643003928 | -2.049194034658716 | 3.929129164106497 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Overhead komunikasi terhitung | 5 | -1.133280452259354 | 2.0874466808979393 | -3.725187844100271 | 1.458626939581563 | 3/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | Overhead komunikasi terhitung | 5 | 6.773225556257832 | 1.050291367016731 | 5.469116578208938 | 8.077334534306726 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | Overhead komunikasi terhitung | 5 | 3.2417412126776277 | 2.1939196475117027 | 0.517630171410449 | 5.9658522539448064 | 0/5 | negatif = lebih rendah |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Overhead komunikasi terhitung | 5 | 4.292603997111691 | 1.4557664473848222 | 2.485031209600959 | 6.100176784622422 | 0/5 | negatif = lebih rendah |
| CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | -2.8781077802824173 | 4.875155736855073 | -8.931413144371916 | 3.1751975838070825 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | Byte jaringan terhitung per pesan diterima | 5 | 8.93751532748394 | 2.5763033429424693 | 5.738612218100264 | 12.136418436867615 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | 5.490177378507282 | 3.548321068757118 | 1.0843548533636573 | 9.895999903650907 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | -1.7907566671581119 | 3.841133331443518 | -6.560153637112024 | 2.9786403027958004 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay rendah × loss rendah [dlow_llow] | Byte jaringan terhitung per pesan diterima | 5 | 0.8521492811241277 | 1.9917230295643218 | -1.6209014990792268 | 3.3252000613274824 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | 1.4367278759175846 | 3.8260821187503966 | -3.3139805451059714 | 6.18743629694114 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | -2.5822271245969546 | 4.554334109755068 | -8.237179824471223 | 3.072725575277315 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay sedang × loss rendah [dmedium_llow] | Byte jaringan terhitung per pesan diterima | 5 | 8.50447395375345 | 1.3265880275335105 | 6.857297359516943 | 10.151650547989957 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | 5.168800918022271 | 3.516970533753454 | 0.8019052235171227 | 9.535696612527419 | tidak ditetapkan | arah membaik tidak ditetapkan |
| CoAP CON | Kondisi berganti-ganti (dynamic) | Byte jaringan terhitung per pesan diterima | 5 | 6.8904990071018 | 2.255982980264106 | 4.089326159947422 | 9.691671854256178 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | Keandalan (PDR) | 5 | 0.0 | 0.0 | 0.0 | 0.0 | 0/5 | PDR positif = lebih tinggi |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | Median latensi | 5 | -38.220758002411735 | 10.409552498944356 | -51.14592457776299 | -25.29559142706048 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | Median latensi | 5 | -1.5065037623682127 | 2.975195472585623 | -5.200696868296622 | 2.187689343560196 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | Median latensi | 5 | -52.102953321864604 | 56.43466854523806 | -122.17584950504923 | 17.96994286132002 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | Median latensi | 5 | -80.45981031078497 | 7.251060411731085 | -89.46319097283204 | -71.45642964873791 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | Median latensi | 5 | -25.792299091266397 | 9.687656245674196 | -37.82111307849391 | -13.763485104038885 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | Median latensi | 5 | -95.66567444180927 | 3.235194085271358 | -99.68269846469248 | -91.64865041892607 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | Median latensi | 5 | -23.194974820203747 | 41.74596053442655 | -75.02943108623646 | 28.63948144582897 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | Median latensi | 5 | -8.796951879718879 | 7.778082761165577 | -18.454717219307522 | 0.8608134598697639 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | Median latensi | 5 | -71.9162302655308 | 20.927386539486857 | -97.90101270810574 | -45.93144782295586 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | Median latensi | 5 | -82.43970164954597 | 6.120320820102074 | -90.03908366932366 | -74.84031962976827 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | Mean latensi | 5 | -28.152453739304697 | 21.270781863847965 | -54.56361779329033 | -1.7412896853190674 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | Mean latensi | 5 | -27.51636046887011 | 25.020704210015868 | -58.58366809615223 | 3.550947158412008 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | Mean latensi | 5 | -23.3548367694381 | 34.24435537722603 | -65.87481998303522 | 19.16514644415902 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | Mean latensi | 5 | -32.676855392946564 | 37.491636758487175 | -79.22887098969305 | 13.875160203799922 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | Mean latensi | 5 | -51.253086194710036 | 30.38539694366027 | -88.98153965078376 | -13.524632738636313 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | Mean latensi | 5 | -37.02649008332113 | 24.079611448179133 | -66.92527670926042 | -7.127703457381841 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | Mean latensi | 5 | -8.381356082187208 | 39.50990956695697 | -57.439388363764245 | 40.676676199389824 | 3/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | Mean latensi | 5 | -42.284534016296085 | 40.78267966136188 | -92.92291910208611 | 8.353851069493942 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | Mean latensi | 5 | -35.10821620962479 | 21.051907408857485 | -61.24761173272227 | -8.968820686527316 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | Mean latensi | 5 | -33.07107057348491 | 64.81368717035369 | -113.54789252375443 | 47.405751376784615 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | P95 latensi | 5 | -16.629562938872443 | 25.957939994083848 | -48.86060249706004 | 15.60147661931516 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | P95 latensi | 5 | -39.032684318646 | 33.49941470630988 | -80.62770152036877 | 2.5623328830767775 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | P95 latensi | 5 | -13.962853992414969 | 31.604282682863083 | -53.2047539887808 | 25.27904600395086 | 3/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | P95 latensi | 5 | 7.886324370496813 | 68.56309131949203 | -77.24599772647362 | 93.01864646746724 | 3/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | P95 latensi | 5 | -94.36936695665534 | 5.041764058794341 | -100.62954387589797 | -88.10919003741272 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | P95 latensi | 5 | -3.7676897691416498 | 14.708279101001006 | -22.03043040438746 | 14.495050866104158 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | P95 latensi | 5 | 5.084561460878211 | 55.438434702075554 | -63.751347025459346 | 73.92046994721576 | 2/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | P95 latensi | 5 | -58.21672681311772 | 46.3925763556124 | -115.82071865780094 | -0.612734968434502 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | P95 latensi | 5 | -25.512948317927094 | 27.377377932272935 | -59.50645286164867 | 8.480556225794484 | 4/5 | negatif = lebih rendah |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | P95 latensi | 5 | -14.529606269842054 | 103.32522939146884 | -142.8248237113746 | 113.7656111716905 | 3/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | Overhead komunikasi terhitung | 5 | 0.38998709339571247 | 1.813349720516966 | -1.861583970723066 | 2.641558157514491 | 2/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | Overhead komunikasi terhitung | 5 | -7.5911012774108 | 1.3883245235262212 | -9.314933856096706 | -5.867268698724893 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | Overhead komunikasi terhitung | 5 | -3.2518127657171134 | 1.8330729075567909 | -5.527873401113082 | -0.9757521303211454 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | Overhead komunikasi terhitung | 5 | 0.8209577948360984 | 1.6484358766484999 | -1.225845686545809 | 2.8677612762180056 | 1/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | Overhead komunikasi terhitung | 5 | -13.212484748942552 | 1.3283899341293937 | -14.861898705727294 | -11.563070792157811 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | Overhead komunikasi terhitung | 5 | -4.89439720580808 | 1.8822099139674178 | -7.231469493043631 | -2.557324918572528 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | Overhead komunikasi terhitung | 5 | 0.37607795513606 | 1.6235443859028977 | -1.6398186583254106 | 2.3919745685975307 | 3/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | Overhead komunikasi terhitung | 5 | -8.144608933886913 | 1.0033322240118985 | -9.390410434680204 | -6.898807433093621 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | Overhead komunikasi terhitung | 5 | -2.796820391545645 | 1.3961851612374776 | -4.5304132410805416 | -1.0632275420107482 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | Overhead komunikasi terhitung | 5 | -2.0791294395320863 | 0.7938341225682839 | -3.0648046900708006 | -1.093454188993372 | 5/5 | negatif = lebih rendah |
| MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | 0.8214590923502143 | 3.960886543333288 | -4.096631129476492 | 5.739549314176921 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | Byte jaringan terhitung per pesan diterima | 5 | -11.139766242814805 | 1.8361763546038223 | -13.419680316679404 | -8.859852168950205 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | -5.509735569669506 | 3.0684355985220377 | -9.319701583161148 | -1.6997695561778654 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | 1.8355424323679081 | 3.5274012421639145 | -2.54430469724627 | 6.215389561982086 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | Byte jaringan terhitung per pesan diterima | 5 | -17.88327083273443 | 1.4653275684645655 | -19.702715320072343 | -16.063826345396514 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | -7.940594183519167 | 2.8988492013963265 | -11.539990873114725 | -4.341197493923609 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | Byte jaringan terhitung per pesan diterima | 5 | 0.8499827122667074 | 3.466236182899751 | -3.4539179653111596 | 5.153883389844575 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | Byte jaringan terhitung per pesan diterima | 5 | -11.867706764414198 | 1.2565546431914416 | -13.42792542664079 | -10.307488102187605 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | Byte jaringan terhitung per pesan diterima | 5 | -4.712596059739251 | 2.2906966415530596 | -7.556871610361963 | -1.8683205091165394 | tidak ditetapkan | arah membaik tidak ditetapkan |
| MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | Byte jaringan terhitung per pesan diterima | 5 | -3.566983213891773 | 1.3050651608290817 | -5.187435639403253 | -1.946530788380294 | tidak ditetapkan | arah membaik tidak ditetapkan |
