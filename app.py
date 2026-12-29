"""
app.py - Lapisan antarmuka (Streamlit) Triase FAQ Beasiswa - Sprint 3
Hanya mengimpor dari core.py. TIDAK ada SYSTEM_PROMPT atau HTTP API di sini.
Jalankan: streamlit run app.py
"""
import traceback

import streamlit as st

from core import MAKS_KARAKTER, AnalisisError, triase_pertanyaan

st.set_page_config(page_title="Triase FAQ Beasiswa", page_icon="🎓", layout="centered")

CONTOH = {
    "Contoh: syarat & jadwal": "Apa saja berkas yang harus disiapkan untuk mendaftar beasiswa dan kapan batas pendaftarannya?",
    "Contoh: kasus pribadi": "Saya IPK 3,4 dan orang tua berpenghasilan rendah, apakah saya pasti lolos?",
    "Contoh: di luar topik": "Resep nasi goreng yang enak bagaimana?",
}

# ---------- State awal ----------
st.session_state.setdefault("sedang_memproses", False)
st.session_state.setdefault("pesan_status", None)  # (jenis, teks) atau None


def isi_contoh(teks: str) -> None:
    """Callback tombol contoh: mengisi kotak input sebelum widget digambar ulang."""
    st.session_state["input_pertanyaan"] = teks


def mulai_proses() -> None:
    """Callback tombol utama: kunci tombol SEBELUM rerun, mencegah klik ganda."""
    st.session_state["sedang_memproses"] = True
    st.session_state["pesan_status"] = None


# ---------- Judul & sidebar ----------
st.title("🎓 Triase Pertanyaan FAQ Beasiswa")
st.caption(
    "Tempel pertanyaan pendaftar beasiswa. Sistem membantu menentukan topik, "
    "apakah pertanyaan masuk cakupan FAQ, dan apakah perlu diteruskan ke panitia."
)

with st.sidebar:
    st.header("Petunjuk singkat")
    st.markdown(
        "- Satu pertanyaan per pemeriksaan\n"
        f"- Maksimal {MAKS_KARAKTER} karakter\n"
        "- Jangan menulis data pribadi sensitif (NIK, password, nomor rekening)\n"
        "- Hasil ini hanya **triase awal**; keputusan kelulusan tetap oleh panitia"
    )
    st.subheader("Coba contoh")
    for label, teks in CONTOH.items():
        st.button(
            label,
            on_click=isi_contoh,
            args=(teks,),
            use_container_width=True,
            disabled=st.session_state["sedang_memproses"],
        )

# ---------- Input ----------
pertanyaan = st.text_area(
    "Pertanyaan pendaftar",
    height=130,
    placeholder="Contoh: Apa saja syarat berkas beasiswa dan kapan pendaftarannya ditutup?",
    key="input_pertanyaan",
)
st.caption(f"{len(pertanyaan)} / {MAKS_KARAKTER} karakter")

st.button(
    "Periksa Pertanyaan",
    type="primary",
    on_click=mulai_proses,
    disabled=st.session_state["sedang_memproses"],
)

# ---------- Proses (berjalan hanya setelah tombol terkunci) ----------
if st.session_state["sedang_memproses"]:
    try:
        if not pertanyaan.strip():
            st.session_state["pesan_status"] = (
                "warning", "Pertanyaan tidak boleh kosong. Silakan tulis pertanyaan terlebih dahulu.")
        elif len(pertanyaan) > MAKS_KARAKTER:
            st.session_state["pesan_status"] = (
                "warning", f"Teks terlalu panjang. Ringkas maksimal {MAKS_KARAKTER} karakter.")
        else:
            with st.spinner("Memeriksa pertanyaan... mohon tunggu."):
                st.session_state["hasil_terakhir"] = triase_pertanyaan(pertanyaan)
    except AnalisisError as err:
        st.session_state.pop("hasil_terakhir", None)
        st.session_state["pesan_status"] = ("error", str(err))
    except Exception:
        traceback.print_exc()  # detail teknis hanya di terminal, bukan di layar pengguna
        st.session_state.pop("hasil_terakhir", None)
        st.session_state["pesan_status"] = (
            "error", "Terjadi kendala tak terduga pada sistem. Silakan coba beberapa saat lagi.")
    finally:
        st.session_state["sedang_memproses"] = False
    st.rerun()  # gambar ulang agar tombol aktif kembali

# ---------- Pesan status (peringatan / error ramah) ----------
pesan = st.session_state["pesan_status"]
if pesan:
    jenis, teks = pesan
    (st.warning if jenis == "warning" else st.error)(teks)

# ---------- Tampilan hasil (dari session_state, tidak memanggil API ulang) ----------
hasil = st.session_state.get("hasil_terakhir")
if hasil:
    st.subheader("Hasil Pemeriksaan")

    c1, c2, c3 = st.columns(3)
    c1.metric("Topik Beasiswa", hasil.get("topik_beasiswa", "-"))
    c2.metric("Status Cakupan", hasil.get("status_cakupan", "-"))
    c3.metric("Perlu Ditinjau Panitia?", "Ya" if hasil.get("perlu_eskalasi_manusia") else "Tidak")

    st.markdown("**Ringkasan pertanyaan**")
    st.write(hasil.get("ringkasan_pertanyaan", "-"))

    if hasil.get("status_cakupan") == "Luar Cakupan":
        st.warning(
            "Pertanyaan ini di luar cakupan FAQ beasiswa. "
            "Silakan arahkan pendaftar untuk menghubungi panitia beasiswa."
        )
    if hasil.get("perlu_eskalasi_manusia"):
        st.info(
            "Perhatian pengelola: pertanyaan ini bersifat spesifik/sensitif dan "
            "perlu diteruskan ke panitia beasiswa. Sistem tidak menentukan kelulusan."
        )

    with st.expander("Lihat data teknis (JSON)"):
        st.json(hasil)
elif not pesan:
    st.info("Belum ada hasil. Tulis pertanyaan atau pilih contoh di sidebar, lalu klik **Periksa Pertanyaan**.")
