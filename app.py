import streamlit as st
from config import supabase
from datetime import datetime

st.set_page_config(page_title="SPMB Kabupaten", layout="wide")

# ===============================
# SESSION PERSIST FIX
# ===============================
if "user" not in st.session_state:
    st.switch_page("pages/1_Login.py")
    st.stop()

# ===============================
# AMBIL PROFILE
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
nama = profile.get("nama", "User")
foto = profile.get("foto_url", None)

# ===============================
# MIDDLEWARE AUDIT LOG
# ===============================
def audit_log(action):
    try:
        supabase.table("audit_logs").insert({
            "user_id": st.session_state["user"],
            "role": role,
            "action": action,
            "timestamp": datetime.utcnow().isoformat()
        }).execute()
    except:
        pass

# ===============================
# CUSTOM HEADER NAVBAR
# ===============================
st.markdown("""
    <style>
        .main-header {
            background: linear-gradient(90deg,#0f172a,#1e293b);
            padding: 15px;
            border-radius: 8px;
            color: white;
        }
        .role-badge {
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="main-header">
    <h2>🎓 Sistem SPMB Kabupaten</h2>
    Transparan • Akuntabel • Sesuai Permendikbudristek
</div>
""", unsafe_allow_html=True)

# ===============================
# SIDEBAR PROFESIONAL
# ===============================
with st.sidebar:
    if foto:
        st.image(foto, width=100)
    else:
        st.image("https://cdn-icons-png.flaticon.com/512/149/149071.png", width=100)

    badge_color = {
        "admin": "#dc2626",
        "sekolah": "#2563eb",
        "peserta": "#16a34a"
    }.get(role, "#64748b")

    st.markdown(f"""
        <div style="text-align:center">
            <b>{nama}</b><br>
            <span style="background:{badge_color};color:white;padding:4px 8px;border-radius:12px;font-size:12px;">
                {role.upper()}
            </span>
        </div>
        <hr>
    """, unsafe_allow_html=True)

    # MENU ROLE BASED
    if role == "admin":
        menu = st.radio("Navigasi", [
            "Dashboard Dinas",
            "Map Sekolah"
        ])
    elif role == "sekolah":
        menu = st.radio("Navigasi", [
            "Dashboard Sekolah"
        ])
    else:
        menu = st.radio("Navigasi", [
            "Dashboard",
            "Pendaftaran"
        ])

    if st.button("🚪 Logout"):
        audit_log("Logout")
        st.session_state.clear()
        st.switch_page("pages/1_Login.py")

# ===============================
# ROUTING
# ===============================

if menu == "Dashboard":
    audit_log("Buka Dashboard Peserta")
    st.switch_page("pages/2_Dashboard_Peserta.py")

elif menu == "Pendaftaran":
    audit_log("Buka Form Pendaftaran")
    st.switch_page("pages/3_Pendaftaran.py")

elif menu == "Dashboard Dinas":
    audit_log("Buka Dashboard Dinas")
    st.switch_page("pages/4_Dashboard_Dinas.py")

elif menu == "Dashboard Sekolah":
    audit_log("Buka Dashboard Sekolah")
    st.switch_page("pages/5_Dashboard_Sekolah.py")

elif menu == "Map Sekolah":
    audit_log("Buka Map Sekolah")
    st.switch_page("pages/6_Map_Sekolah.py")
