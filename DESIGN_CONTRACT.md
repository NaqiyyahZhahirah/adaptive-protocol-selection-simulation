Review dan revisi `DESIGN_CONTRACT.md` berdasarkan catatan berikut.

**Batasan:**
- Jangan mengubah file Python.
- Jangan menjalankan eksperimen.
- Jangan menghapus atau mengubah hasil eksperimen lama.
- Jangan mulai implementasi.

**Revisi yang harus dilakukan:**

1. **Verifikasi kuantil CAIDA**
   - Periksa kembali tabel dan artefak analisis CAIDA yang menjadi sumber angka.
   - Pastikan apakah 218.63 ms merupakan P70 atau P75.
   - Jangan mengandalkan asumsi dari dokumen audit sebelumnya jika bertentangan dengan tabel sumber.
   - Perbarui seluruh penyebutan kuantil secara konsisten.

2. **Perjelas semantik CoAP**
   - Bedakan Empty ACK, piggybacked response, dan separate response.
   - Jelaskan kapan response dikirim relatif terhadap AIM.
   - Pastikan response protokol tidak dianggap sebagai bukti application delivery.
   - Periksa apakah desain tersebut konsisten dengan cara kerja MQTT subscriber dan PUBACK.

3. **Perjelas rancangan eksperimen utama**
   - Evaluasi penggunaan uniform distribution untuk synthetic application delay.
   - Evaluasi `p_fail=0` pada eksperimen utama agar pengaruh delay dapat diisolasi.
   - Pisahkan eksperimen sensitivity analysis untuk synthetic application delivery failure.
   - Jangan menetapkan angka probabilitas failure tanpa justifikasi.

4. **Perjelas deadline dan late delivery**
   - Bedakan timeout protokol dengan application delivery deadline.
   - Jelaskan status pesan yang masih pending ketika run ditutup.
   - Jelaskan bagaimana late delivery dicatat dan dihitung dalam PDR.

5. **Periksa konsistensi Adaptive Controller**
   - Pastikan input fuzzy tidak lagi disebut RTT atau packet loss jika yang diamati adalah application delivery latency dan application delivery failure.
   - Jangan mempertahankan membership function lama tanpa evaluasi kesesuaian rentang dan maknanya.

**Output:**
- Revisi lengkap `DESIGN_CONTRACT.md`.
- Daftar perubahan yang dilakukan.
- Daftar keputusan yang sudah final dan masih membutuhkan persetujuan.
- Daftar risiko metodologis yang masih tersisa.

Setelah selesai, berhenti. Jangan melakukan coding atau eksperimen.