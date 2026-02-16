import streamlit as st
from services.auth_service import login, register

st.title("Login / Register SPMB")

menu = st.radio("Pilih Menu", ["Login", "Register"])

if menu == "Login":
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login(email, password)
        if user:
            st.session_state["user"] = user.id
            st.success("Login berhasil")
            st.switch_page("app.py")

else:
    nama = st.text_input("Nama Lengkap")
    nik = st.text_input("NIK")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        user = register(email, password, nama, nik)
        if user:
            st.success("Registrasi berhasil, silakan login")
