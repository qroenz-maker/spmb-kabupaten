import streamlit as st
from config import supabase

if "user" not in st.session_state:
    st.warning("Login dulu")
    st.switch_page("pages/1_Login.py")

st.title("Form Pendaftaran")

# Ambil data sekolah
schools = supabase.table("schools").select("*").execute().data

if not schools:
    st.error("Belum ada data sekolah di database")
    st.stop()

school_names = {s["nama"]: s["id"] for s in schools}

sekolah = st.selectbox("Pilih Sekolah", list(school_names.keys()))
jalur = st.selectbox("Jalur", ["Domisili", "Afirmasi", "Prestasi", "Mutasi"])
jarak = st.number_input("Jarak (km)", min_value=0.0)
nilai = st.number_input("Nilai (khusus prestasi)", min_value=0.0)

from services.queue_service import masuk_antrian
masuk_antrian(st.session_state["user"], jalur)

lock = supabase.table("system_lock").select("locked").eq("id",1).execute().data[0]["locked"]

if lock:
    st.error("Sistem sedang dikunci untuk proses seleksi")
    st.stop()


if st.button("Daftar"):
    supabase.table("applications").insert({
        "user_id": st.session_state["user"],
        "school_id": school_names[sekolah],
        "jalur": jalur,
        "jarak": jarak,
        "nilai": nilai
    }).execute()

    st.success("Pendaftaran berhasil")

from services.pdf_service import generate_pdf

file = generate_pdf("Peserta", sekolah, jalur)

with open(file, "rb") as f:
    st.download_button("Download Bukti PDF", f, file_name=file)

