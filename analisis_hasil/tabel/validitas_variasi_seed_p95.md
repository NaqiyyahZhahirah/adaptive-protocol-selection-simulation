# Variasi antar-seed untuk P95 latensi; DATA_SEED tetap 0. Unit analisis: run. n = 5 per sel. Statistik: mean, SD sampel, dan CV P95 per kondisi; lima seed jaringan saja. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| dataset | Skenario | Variasi kondisi jaringan | jumlah_seed | P95_mean_ms | P95_sd_ms | P95_CV_pct |
| --- | --- | --- | --- | --- | --- | --- |
| Karakterisasi | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 5559.805200000001 | 2326.4637675939803 | 41.84433957495453 |
| Karakterisasi | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 195.43869999999995 | 6.490621123975714 | 3.3210521375631923 |
| Karakterisasi | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 2725.3893 | 85.23095863490546 | 3.127294828482135 |
| Karakterisasi | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 4961.980999999999 | 1868.6336881647637 | 37.65902546109637 |
| Karakterisasi | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 5 | 39.75829999999996 | 5.937351004446304 | 14.933613872943035 |
| Karakterisasi | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 2547.3402999999994 | 160.7325452049923 | 6.309818331103714 |
| Karakterisasi | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 4672.8117 | 2317.765504417902 | 49.60108930599326 |
| Karakterisasi | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 5 | 124.32279999999996 | 3.5878874633968296 | 2.8859448656214557 |
| Karakterisasi | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 2687.599299999999 | 78.53306028243742 | 2.922052416163282 |
| Karakterisasi | CoAP NON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 185.40709999999999 | 1.7794448713011504 | 0.9597501235395789 |
| Karakterisasi | CoAP NON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 184.3867 | 1.4997196654708507 | 0.81335566256723 |
| Karakterisasi | CoAP NON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 185.74359999999996 | 1.242849669107249 | 0.6691211267075955 |
| Karakterisasi | CoAP NON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 36.0757 | 3.5908327655294663 | 9.953605239896847 |
| Karakterisasi | CoAP NON | Delay rendah × loss rendah [dlow_llow] | 5 | 31.213 | 2.7344941031203507 | 8.76075386255839 |
| Karakterisasi | CoAP NON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 34.5939 | 2.312966828555915 | 6.686053982222053 |
| Karakterisasi | CoAP NON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 114.52849999999998 | 2.986911866794866 | 2.608007497517969 |
| Karakterisasi | CoAP NON | Delay sedang × loss rendah [dmedium_llow] | 5 | 113.98989999999999 | 1.3257646095744129 | 1.1630544544511514 |
| Karakterisasi | CoAP NON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 114.6385 | 3.747639757233875 | 3.2690935045677283 |
| Karakterisasi | MQTT QoS 0 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 17994.722499999996 | 9997.99957829708 | 55.56073219966066 |
| Karakterisasi | MQTT QoS 0 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 1720.0546999999983 | 1318.600943879419 | 76.66040759514335 |
| Karakterisasi | MQTT QoS 0 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 3538.823199999998 | 1221.664491434052 | 34.5217724195448 |
| Karakterisasi | MQTT QoS 0 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 17868.613999999994 | 9980.01113208643 | 55.85218379045198 |
| Karakterisasi | MQTT QoS 0 | Delay rendah × loss rendah [dlow_llow] | 5 | 1402.7384999999979 | 1409.0081591742537 | 100.44695851537945 |
| Karakterisasi | MQTT QoS 0 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 3424.866499999998 | 1238.4471657563245 | 36.160450801697685 |
| Karakterisasi | MQTT QoS 0 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 17932.470199999996 | 10026.359424180702 | 55.9117584602522 |
| Karakterisasi | MQTT QoS 0 | Delay sedang × loss rendah [dmedium_llow] | 5 | 1676.6332999999988 | 1346.0719437298644 | 80.28421860223493 |
| Karakterisasi | MQTT QoS 0 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 3504.888299999998 | 1247.1480405013358 | 35.58310376114801 |
| Karakterisasi | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 18559.8641 | 9745.954408512816 | 52.510914713609445 |
| Karakterisasi | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 1853.4511999999982 | 1411.094915949825 | 76.13337302594353 |
| Karakterisasi | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 2945.836399999999 | 649.8047005033877 | 22.05841100012845 |
| Karakterisasi | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 15483.743899999998 | 8449.406022773246 | 54.56952838630487 |
| Karakterisasi | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 5 | 1537.3233999999977 | 1309.209656222093 | 85.16162937623241 |
| Karakterisasi | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 4754.5657999999985 | 3963.077339023639 | 83.35308639589425 |
| Karakterisasi | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 13813.390099999999 | 8617.701256935192 | 62.386577042627586 |
| Karakterisasi | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 5 | 1578.299599999999 | 1389.1043542188143 | 88.0127166108903 |
| Karakterisasi | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 3205.006799999998 | 1302.052934148299 | 40.62559037778953 |
| Karakterisasi | MQTT QoS 2 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 31425.880899999996 | 6412.474598353659 | 20.405075099593024 |
| Karakterisasi | MQTT QoS 2 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 3322.0810999999985 | 1709.1093094987143 | 51.4469472012202 |
| Karakterisasi | MQTT QoS 2 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 10696.080699999999 | 4603.958082033457 | 43.04341198578894 |
| Karakterisasi | MQTT QoS 2 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 32244.114299999994 | 6770.90847267327 | 20.99889737915137 |
| Karakterisasi | MQTT QoS 2 | Delay rendah × loss rendah [dlow_llow] | 5 | 3123.525599999998 | 1858.3210902897788 | 59.49434479710298 |
| Karakterisasi | MQTT QoS 2 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 9959.351099999998 | 4368.714011955768 | 43.86544834186807 |
| Karakterisasi | MQTT QoS 2 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 30807.009599999998 | 5815.772044629535 | 18.878080411379933 |
| Karakterisasi | MQTT QoS 2 | Delay sedang × loss rendah [dmedium_llow] | 5 | 3533.4262999999983 | 2161.8911290418437 | 61.18398816021279 |
| Karakterisasi | MQTT QoS 2 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 10000.860499999999 | 4571.505829875601 | 45.71112485646212 |
| Komparatif | Adaptif | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 15837.324499999997 | 6930.721664177268 | 43.761947696261885 |
| Komparatif | Adaptif | Delay tinggi × loss rendah [dhigh_llow] | 5 | 745.9232999999983 | 252.4320159376093 | 33.841551261049204 |
| Komparatif | Adaptif | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 3010.114899999999 | 689.4290327455191 | 22.90374472899753 |
| Komparatif | Adaptif | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 10095.005899999995 | 4886.55983996274 | 48.40571554260055 |
| Komparatif | Adaptif | Delay rendah × loss rendah [dlow_llow] | 5 | 56.345499999999944 | 40.933169601498 | 72.64674126859828 |
| Komparatif | Adaptif | Delay rendah × loss sedang [dlow_lmedium] | 5 | 2405.5455999999986 | 200.04184116966726 | 8.315861531357685 |
| Komparatif | Adaptif | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 14615.3402 | 8455.2539423027 | 57.85191330888554 |
| Komparatif | Adaptif | Delay sedang × loss rendah [dmedium_llow] | 5 | 397.45609999999954 | 366.57671699614895 | 92.23074372141964 |
| Komparatif | Adaptif | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 2544.307099999998 | 295.88161055382653 | 11.629162633466171 |
| Komparatif | Adaptif | Kondisi berganti-ganti (dynamic) | 5 | 9621.274499999996 | 10919.841157583474 | 113.49682578522707 |
| Komparatif | CoAP CON | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 5395.6078 | 2141.430498002931 | 39.6884017033805 |
| Komparatif | CoAP CON | Delay tinggi × loss rendah [dhigh_llow] | 5 | 208.27549999999928 | 14.785656233321683 | 7.099085698184249 |
| Komparatif | CoAP CON | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 2816.075299999999 | 118.99388308574964 | 4.225522062060971 |
| Komparatif | CoAP CON | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 5169.982299999999 | 2031.3663511288275 | 39.291553302393865 |
| Komparatif | CoAP CON | Delay rendah × loss rendah [dlow_llow] | 5 | 39.15889999999997 | 4.983960829500977 | 12.727530215355848 |
| Komparatif | CoAP CON | Delay rendah × loss sedang [dlow_lmedium] | 5 | 2583.2890999999995 | 200.63536180263668 | 7.766663119611224 |
| Komparatif | CoAP CON | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 4705.377699999999 | 2349.588979860482 | 49.93412069472091 |
| Komparatif | CoAP CON | Delay sedang × loss rendah [dmedium_llow] | 5 | 125.09059999999995 | 3.503368314922066 | 2.8006647301412473 |
| Komparatif | CoAP CON | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 2651.8311999999996 | 170.56217064629257 | 6.431863787042426 |
| Komparatif | CoAP CON | Kondisi berganti-ganti (dynamic) | 5 | 2676.7671 | 78.75960678418858 | 2.9423406610230893 |
| Komparatif | MQTT QoS 1 | Delay tinggi × loss tinggi [dhigh_lhigh] | 5 | 20055.896099999998 | 7971.400127936585 | 39.74591854779596 |
| Komparatif | MQTT QoS 1 | Delay tinggi × loss rendah [dhigh_llow] | 5 | 1655.9488999999994 | 1411.4612134292497 | 85.23579522467452 |
| Komparatif | MQTT QoS 1 | Delay tinggi × loss sedang [dhigh_lmedium] | 5 | 4611.4043999999985 | 4096.617418361996 | 88.83665501906528 |
| Komparatif | MQTT QoS 1 | Delay rendah × loss tinggi [dlow_lhigh] | 5 | 10916.032799999997 | 4171.217900370773 | 38.21184835914724 |
| Komparatif | MQTT QoS 1 | Delay rendah × loss rendah [dlow_llow] | 5 | 1478.452599999998 | 1260.2863169074596 | 85.24360651856281 |
| Komparatif | MQTT QoS 1 | Delay rendah × loss sedang [dlow_lmedium] | 5 | 2522.814299999999 | 204.36468109197628 | 8.100662862580743 |
| Komparatif | MQTT QoS 1 | Delay sedang × loss tinggi [dmedium_lhigh] | 5 | 15416.796799999996 | 8463.226949215601 | 54.89614385535394 |
| Komparatif | MQTT QoS 1 | Delay sedang × loss rendah [dmedium_llow] | 5 | 1726.793699999999 | 1409.693561310027 | 81.6364781334347 |
| Komparatif | MQTT QoS 1 | Delay sedang × loss sedang [dmedium_lmedium] | 5 | 3787.9940999999985 | 1318.4549774590982 | 34.80615182212397 |
| Komparatif | MQTT QoS 1 | Kondisi berganti-ganti (dynamic) | 5 | 14488.035999999996 | 8492.463871841523 | 58.617081513612504 |
