import streamlit as st
import pandas as pd
from config import supabase

st.title("Dashboard Dinas")

apps = supabase.table("applications")\
    .select("*")\
    .range(0, 500)\
    .execute().data


if not apps:
    st.warning("Belum ada pendaftar")
    st.stop()

df = pd.DataFrame(apps)

st.metric("Total Pendaftar", len(df))

st.subheader("Pendaftar per Jalur")
st.bar_chart(df["jalur"].value_counts())

st.subheader("Status")
st.write(df.groupby("status").size())

from services.selection_service import jalankan_seleksi

schools = supabase.table("schools").select("*").execute().data

if schools:
    nama_map = {s["nama"]: s["id"] for s in schools}
    pilih = st.selectbox("Pilih Sekolah untuk Seleksi", list(nama_map.keys()))

    if st.button("Jalankan Seleksi"):
        hasil = jalankan_seleksi(nama_map[pilih])
        st.success(hasil)

online = supabase.table("access_queue")\
    .select("*")\
    .eq("status","active")\
    .execute().data

st.metric("User Online", len(online))

if st.button("Lock Sistem"):
    supabase.table("system_lock").update({"locked": True}).eq("id",1).execute()
