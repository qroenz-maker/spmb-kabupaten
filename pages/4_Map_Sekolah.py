import streamlit as st
import folium
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster
from config import supabase

st.title("Map Sekolah")

schools = supabase.table("schools").select("*").execute().data

if not schools:
    st.warning("Belum ada data sekolah")
    st.stop()

# Koordinat default kabupaten (ubah sesuai daerahmu)
default_lat = -6.200000
default_lng = 106.816666

m = folium.Map(location=[default_lat, default_lng], zoom_start=11)

marker_cluster = MarkerCluster().add_to(m)

for s in schools:
    lat = s.get("latitude")
    lng = s.get("longitude")

    if lat is None or lng is None:
        continue

    try:
        lat = float(lat)
        lng = float(lng)

        # Warna beda per jenjang
        jenjang = s.get("jenjang", "SMP")

        if jenjang == "SD":
            color = "green"
        elif jenjang == "SMP":
            color = "blue"
        elif jenjang == "SMA":
            color = "red"
        else:
            color = "cadetblue"

        icon = folium.Icon(
            icon="school",
            prefix="fa",
            color=color
        )

        folium.Marker(
            location=[lat, lng],
            popup=f"""
            <b>{s['nama']}</b><br>
            Jenjang: {s['jenjang']}<br>
            Kuota: {s['kuota']}
            """,
            tooltip=s["nama"],
            icon=icon
        ).add_to(marker_cluster)

    except:
        continue

st_folium(m, width=1000, height=650)
