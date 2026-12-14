# Interface Streamlit — simulasi pemilihan protokol adaptif

Dashboard ini menampilkan CSV hasil simulasi yang sudah ada di `results*/comparative*` dan menjelaskan pipeline OpenAQ, kalibrasi rentang CAIDA, emulasi jaringan, inferensi fuzzy, serta metrik hasil. Data dibaca langsung dari folder proyek; tidak ada simulasi ulang yang berjalan ketika dashboard dibuka.

## Menjalankan

Dari root repository:

```bash
pip install -r streamlit_interface/requirements.txt
streamlit run streamlit_interface/app.py
```

Pilih direktori hasil dan filter kondisi/seed lewat sidebar. Untuk membagikan dashboard sebagai proyek mandiri, folder ini tetap membutuhkan direktori data `results*/comparative*` dan `OpenAQ-dataset/data` di root repository.

## Interpretasi

- PDR dan latensi diturunkan dari `messages.csv` serta `runs.csv`.
- Grafik menunjukkan rerata antar-run yang sedang dipilih.
- CAIDA menjadi acuan parameter RTT; loss dan delay aktual di eksperimen adalah hasil emulasi jaringan.
- Kategori normal memakai CoAP CON sebagai aturan prioritas; kategori warning/kritis menggunakan keputusan fuzzy.
