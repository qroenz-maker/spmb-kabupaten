import streamlit as st
from config import supabase

st.set_page_config(page_title="SPMB Kabupaten", layout="wide")

# ===============================
# CEK LOGIN
# ===============================
if "user" not in st.session_state:
    st.switch_page("pages/1_Login.py")

# ===============================
# AMBIL PROFILE & ROLE
# ===============================
profile = supabase.table("profiles") \
    .select("*") \
    .eq("id", st.session_state["user"]) \
    .execute().data

if not profile:
    st.error("Profile tidak ditemukan")
    st.stop()

profile = profile[0]
role = profile["role"]

st.sidebar.title("Menu")

# ===============================
# MENU BERDASARKAN ROLE
# ===============================

if role == "admin":
    menu = st.sidebar.radio("Navigasi", [
        "Dashboard Dinas",
        "Map Sekolah"
    ])

elif role == "sekolah":
    menu = st.sidebar.radio("Navigasi", [
        "Dashboard Sekolah"
    ])

else:  # peserta
    menu = st.sidebar.radio("Navigasi", [
        "Dashboard",
        "Pendaftaran"
    ])

# ===============================
# ROUTING HALAMAN
# ===============================

if menu == "Dashboard":
    st.title("Dashboard Peserta")

elif menu == "Pendaftaran":
    st.switch_page("pages/2_Pendaftaran.py")

elif menu == "Dashboard Dinas":
    st.switch_page("pages/3_Dashboard_Dinas.py")

elif menu == "Dashboard Sekolah":
    st.title("Dashboard Sekolah")
    st.write("Menampilkan data sesuai sekolah Anda")

elif menu == "Map Sekolah":
    st.switch_page("pages/4_Map_Sekolah.py")

# ===============================
# LOGOUT
# ===============================

if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.switch_page("pages/1_Login.py")
