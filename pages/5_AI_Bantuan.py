import streamlit as st
from services.ai_service import tanya_ai

st.title("AI Bantuan SPMB")

pertanyaan = st.text_input("Tanyakan sesuatu tentang SPMB")

if st.button("Tanya"):
    jawaban = tanya_ai(pertanyaan)
    st.write(jawaban)
