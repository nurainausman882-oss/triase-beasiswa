# Triase FAQ Beasiswa - Core Logic (Sprint 1)

Modul `core.py` menerima pertanyaan pendaftar beasiswa, memanggil LLM (Gemini), dan mengembalikan JSON:
`topik_beasiswa`, `status_cakupan`, `ringkasan_pertanyaan`, `perlu_eskalasi_manusia`.

## Cara Menjalankan
1. Clone repositori:
   `git clone <URL_REPOSITORI>` lalu `cd triase-beasiswa`
2. Buat & aktifkan virtual environment:
   - Windows: `python -m venv .venv` lalu `.venv\Scripts\activate`
   - macOS/Linux: `python3 -m venv .venv` lalu `source .venv/bin/activate`
3. Pasang dependensi: `pip install -r requirements.txt`
4. Salin `.env.example` menjadi `.env` (Windows: `copy .env.example .env`; macOS/Linux: `cp .env.example .env`),
   lalu isi `GEMINI_API_KEY` Anda sendiri di `.env`. Jangan pernah commit berkas `.env`.
5. Jalankan: `python core.py`, lalu ketik pertanyaan di terminal.

## Pengujian
Lihat `catatan_uji.md` untuk 3 kasus uji (U1 normal, U2 parsial, U3 ekstrem).

## Catatan
- Hasil AI hanya triase awal; panitia beasiswa tetap memverifikasi dan memutuskan.
- UI (Streamlit) baru dibuat di Sprint 2.
