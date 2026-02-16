import streamlit as st
from config import supabase

def login(email, password):
    try:
        res = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        return res.user
    except Exception as e:
        st.error("Login gagal")
        return None

def register(email, password, nama, nik):
    try:
        res = supabase.auth.sign_up({
            "email": email,
            "password": password
        })
        user = res.user

        if user:
            supabase.table("profiles").insert({
                "id": user.id,
                "nama": nama,
                "nik": nik,
                "role": "peserta"
            }).execute()

        return user
    except:
        st.error("Registrasi gagal")
        return None
