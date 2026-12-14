# Paket Lampiran Kode Penelitian

Paket ini berisi naskah lampiran yang dapat disunting untuk skripsi dan salinan lengkap sumber kode yang berkaitan langsung dengan pengolahan data, simulasi, analisis, serta interface.

## Isi folder

- `Lampiran_Kode_Penelitian.md` — naskah berbahasa Indonesia dengan konteks dan potongan kode utama. Nomor lampiran/tabel dapat disesuaikan dengan pedoman kampus.
- `kode_lengkap/` — salinan berkas sumber proyek sebagaimana adanya saat paket ini dibuat. Folder ini melengkapi potongan kode pada naskah agar kode penuh tersedia untuk penelusuran/replikasi.

## Catatan penting

Kode merupakan snapshot proyek saat ini. Pemeriksaan data sebelumnya menemukan bahwa estimator di `simulation/adaptive_scheme.py` dapat menghasilkan nilai loss di atas 30%; mesin fuzzy membatasi masukan tersebut ke domain 0–30%. Jangan menyebut nilai diagnostik itu sebagai packet loss aktual tanpa menjelaskan definisi estimator dan pembatasan input. Jika kode atau eksperimen diperbarui, buat snapshot lampiran baru yang sesuai dengan CSV final.

Jangan menyertakan `.env`, API key, virtual environment, pustaka pihak ketiga, atau data mentah berukuran besar ke lampiran kode. Dependensi proyek dirujuk melalui `requirements.txt`.
