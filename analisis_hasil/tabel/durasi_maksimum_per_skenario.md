# Durasi maksimum per skenario (ambang indikasi 90% dari 130 s). Unit analisis: run. n = seluruh run tersedia per sel. Statistik: maksimum durasi dan jumlah run. Satuan: ms, %, pesan, atau byte/pesan sesuai metrik.

| dataset | Skenario | duration_maks_s | n_run | indikasi_mendekati_batas_drain |
| --- | --- | --- | --- | --- |
| Karakterisasi | CoAP CON | 142.5 | 45 | True |
| Karakterisasi | CoAP NON | 143.4 | 45 | True |
| Karakterisasi | MQTT QoS 0 | 44.0 | 45 | False |
| Karakterisasi | MQTT QoS 1 | 47.6 | 45 | False |
| Karakterisasi | MQTT QoS 2 | 63.8 | 45 | False |
| Komparatif | Adaptif | 101.8 | 50 | False |
| Komparatif | CoAP CON | 142.7 | 50 | True |
| Komparatif | MQTT QoS 1 | 47.7 | 50 | False |
