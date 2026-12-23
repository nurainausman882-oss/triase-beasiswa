# Catatan Pengujian & Peer Review - Sprint 2 (Kelompok 3: Triase FAQ Beasiswa)

## Uji Browser (isi kolom "Hasil" dari pengamatan nyata)
| ID | Tindakan | Perilaku yang diharapkan | Hasil | Status |
|---|---|---|---|---|
| T-1 | Buka localhost:8501 tanpa mengetik | Judul, sidebar, placeholder, pesan "Belum ada hasil" | | |
| T-2 | Klik "Periksa Pertanyaan" saat kosong/spasi | st.warning kuning, tanpa crash/API | | |
| T-3 | Klik contoh "syarat & jadwal" lalu Periksa | Spinner, lalu 3 metrik + ringkasan | | |
| T-4 | Klik contoh "kasus pribadi" lalu Periksa | Eskalasi = Ya + pesan rujukan ke panitia | | |
| T-5 | Klik contoh "di luar topik" | Status = Luar Cakupan + peringatan rujukan | | |
| T-6 | Matikan internet lalu Periksa | st.error ramah, tanpa traceback | | |

## Peer Review Internal (Tabel 10.5) - isi setelah sesi review 30-45 menit
| No | Pertanyaan | Ya/Tidak | Catatan |
|---|---|---|---|
| 1 | UI memanggil core.py, bukan salinan prompt? | | |
| 2 | Label field mudah dipahami non-TI? | | |
| 3 | Empty state, peringatan kosong, spinner tersedia? | | |
| 4 | Contoh masukan siap untuk demo 5 menit? | | |
| 5 | README cukup jelas untuk anggota baru? | | |
| 6 | Ada bug/tampilan aneh di browser? | | |
| 7 | Skema JSON UI konsisten dengan proposal UTS? | | |
| 8 | Siap stress test Sprint 3? | | |
