# Triase FAQ Beasiswa (Kelompok 3) - Sprint 1-3

Sistem membantu pengelola beasiswa menyaring pertanyaan pendaftar: menentukan topik, status cakupan
(Dalam/Luar Cakupan), ringkasan, dan perlu tidaknya diteruskan ke panitia.

## Struktur Folder
| Berkas | Peran |
|---|---|
| `core.py` | "Otak" sistem: prompt, pemanggilan API LLM, dekode & validasi JSON, error handling (`AnalisisError`). Fungsi utama `triase_pertanyaan(pertanyaan) -> dict`. Tidak mengimpor Streamlit. |
| `app.py` | Antarmuka web Streamlit. Hanya mengimpor `core.py`, tanpa salinan prompt atau kode API. |
| `.env` | Kunci API (lokal, TIDAK di-commit). |
| `.env.example` | Template variabel lingkungan tanpa kunci asli. |
| `requirements.txt` | Dependensi: python-dotenv, requests, streamlit. |
| `catatan_uji.md` | Hasil uji terminal Sprint 1 (U1-U3). |
| `catatan_sprint2.md` | Hasil uji browser & peer review Sprint 2. |
| `catatan_sprint3.md` | Log stress test S1-S8 & changelog prompt Sprint 3. |

## Persiapan
1. Clone repositori: `git clone https://github.com/nurainausman882-oss/triase-beasiswa.git` lalu `cd triase-beasiswa`
2. Buat & aktifkan venv:
   - Windows: `python -m venv .venv` lalu `.venv\Scripts\activate`
     (jika diblokir: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)
   - macOS/Linux: `python3 -m venv .venv` lalu `source .venv/bin/activate`
3. Pasang dependensi: `pip install -r requirements.txt`
4. Salin `.env.example` menjadi `.env`, isi `GEMINI_API_KEY` Anda sendiri. Jangan di-commit.

## Menjalankan
- Uji terminal: `python core.py`
- Antarmuka web: `streamlit run app.py` lalu buka `http://localhost:8501`

## Penanganan Kesalahan (Sprint 3)
| Kondisi | Perilaku |
|---|---|
| Input kosong / spasi | Peringatan ramah, API tidak dipanggil |
| Teks > 2000 karakter | Peringatan batas karakter, API tidak dipanggil |
| Internet putus / timeout (60 dtk) | Pesan error ramah, tanpa traceback |
| API key salah (401/403) / kuota habis (429) / model tidak ada (404) | Pesan error ramah tanpa menampilkan key |
| Respons AI bukan JSON / kunci kurang | Pesan "tidak sesuai skema", pengguna diminta mengulang |
| Klik ganda | Tombol dikunci selama proses |

## Catatan
- Hasil sistem hanya triase awal; keputusan akhir tetap oleh panitia beasiswa.
- Jika muncul error `removeChild` di browser, matikan terjemahan otomatis (atau pakai Chrome).
