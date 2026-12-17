| Temuan                                                 | Tindakan                                                              | Alasan                         |
|:-------------------------------------------------------|:----------------------------------------------------------------------|:-------------------------------|
| Notebook lama berisi output/analisis sangat besar      | Diganti dengan notebook final ringkas berbasis RM1-RM3                | Relevansi dan reproducibility  |
| Narasi Priority Override pada beberapa project UI lama | Narasi di Streamlit diperbaiki; notebook final tidak memakai override | Relevansi implementasi terbaru |
| Grafik/tabel duplikat dari notebook lama               | Hapus output dan regenerasi artefak final                             | Menghindari redundansi         |
| Threshold 40/60 tanpa eksperimen terpisah              | Tidak dibuat performa fiktif; dilakukan sensitivitas score saja       | Validitas metodologi           |
| Profil CAIDA tidak tersedia                            | Catat tidak dihitung, bukan dibuat dari asumsi                        | Tidak mengarang data           |