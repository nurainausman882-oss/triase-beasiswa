# Triase FAQ Beasiswa (Kelompok 3) - Sprint 1 & 2

Sistem membantu pengelola beasiswa menyaring pertanyaan pendaftar: menentukan topik, status cakupan
(Dalam/Luar Cakupan), ringkasan, dan perlu tidaknya diteruskan ke panitia.

## Struktur Folder
| Berkas | Peran |
|---|---|
| `core.py` | "Otak" sistem: prompt, pemanggilan API LLM, dekode & validasi JSON. Fungsi utama `triase_pertanyaan(pertanyaan) -> dict`. Tidak mengimpor Streamlit. |
| `app.py` | Antarmuka web Streamlit. Hanya mengimpor `core.py`, tanpa salinan prompt atau kode API. |
| `.env` | Kunci API (lokal, TIDAK di-commit). |
| `.env.example` | Template variabel lingkungan tanpa kunci asli. |
| `requirements.txt` | Dependensi: python-dotenv, requests, streamlit. |
| `catatan_uji.md` | Hasil uji terminal Sprint 1 (U1-U3). |

## Persiapan
1. Clone repositori: `git clone <Uhttps://github.com/nurainausman882-oss/triase-beasiswa.git>` lalu `cd` ke foldernya.
2. Buat & aktifkan venv:
   - Windows: `python -m venv .venv` lalu `.venv\Scripts\activate`
     (jika diblokir: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)
   - macOS/Linux: `python3 -m venv .venv` lalu `source .venv/bin/activate`
3. Pasang dependensi: `pip install -r requirements.txt`
4. Salin `.env.example` menjadi `.env`, lalu isi `GEMINI_API_KEY` Anda sendiri. Jangan di-commit.

## Menjalankan
- Uji terminal (Sprint 1): `python core.py`
- Antarmuka web (Sprint 2): `streamlit run app.py` lalu buka `http://localhost:8501`

## Catatan
- Hasil sistem hanya triase awal; keputusan akhir tetap oleh panitia beasiswa.
- Stress test dan perbaikan prompt berlapis dijadwalkan pada Sprint 3.
