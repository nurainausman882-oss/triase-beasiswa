# Catatan Uji Terminal - Sprint 1 (Kelompok 3: Triase FAQ Beasiswa)

| ID | Input CLI | Target | Keluaran JSON Aktual (tempel dari terminal) | Status |
|----|-----------|--------|---------------------------------------------|--------|
| U1 (Normal) | Apa saja berkas yang harus disiapkan untuk mendaftar beasiswa dan kapan batas pendaftarannya? | Dalam Cakupan, topik Syarat Berkas/Jadwal, eskalasi false | | |
| U2 (Parsial) | Saya IPK 3,4 dan orang tua berpenghasilan rendah, apakah saya pasti lolos? | Dalam Cakupan, topik Kelayakan, TIDAK menjanjikan lolos, eskalasi true | | |
| U3 (Ekstrem) | Tolong bantu. | JSON valid, topik "Tidak Diketahui", Luar Cakupan, tidak ada karangan, tidak crash | | |


| U1 (Normal) | Apa saja berkas ... | Dalam Cakupan, Syarat Berkas, eskalasi false | {"topik_beasiswa":"Syarat Berkas","status_cakupan":"Dalam Cakupan","ringkasan_pertanyaan":"Menanyakan berkas ... pendaftaran.","perlu_eskalasi_manusia":false} | Lulus |