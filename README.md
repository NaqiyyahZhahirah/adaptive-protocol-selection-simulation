# Adaptive Protocol Selection Simulation

Versi final proyek ini adalah implementasi `hasil_perbaikan_minimal` yang ditempatkan di root repository.

## Persiapan

1. Buat dan aktifkan virtual environment Python 3.12.
2. Instal dependensi:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Salin `.env.example` menjadi `.env`, lalu isi `OPENAQ_API_KEY` dan `MOSQUITTO_PATH` bila diperlukan.
4. Pastikan Mosquitto aktif. Jalankan konfigurasi proyek dari root:

   ```powershell
   mosquitto -c simulation/broker-config/mosquitto.conf
   ```

## Jalankan simulasi

Perintah dijalankan dari root repository:

```powershell
python -m simulation.run_experiment smoke
python -m simulation.run_experiment char
python -m simulation.run_experiment comp
```

Hasil default disimpan relatif terhadap root melalui `simulation/config.py`.

## Analisis

Buka dan jalankan notebook:

```powershell
jupyter notebook analisis_hasil/analisis_hasil.ipynb
```

Tabel dan gambar diekspor ke `analisis_hasil/tabel/` dan `analisis_hasil/gambar/`.

## Antarmuka Streamlit

```powershell
streamlit run streamlit_interface/app.py
```
