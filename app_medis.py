import streamlit as st
import google.generativeai as genai
import time

# --- KONFIGURASI API KEY AMAN (SECRETS) ---
# Kode ini akan mengambil kunci dari "Brankas" Streamlit Cloud
try:
    # Mengambil key bernama 'GOOGLE_API_KEY' dari secrets
    api_key = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
except Exception:
    st.error("⚠️ API Key belum diatur di Streamlit Secrets! Aplikasi tidak bisa jalan.")
    st.stop()

# Setup Halaman
st.set_page_config(page_title="MediCheck AI", page_icon="🏥", layout="centered")
st.markdown("""<style>.stAlert { border-radius: 10px; }</style>""", unsafe_allow_html=True)

st.title("🏥 MediCheck AI: Analisis Gejala")
st.warning("⚠️ **Disclaimer:** Aplikasi ini hanya untuk simulasi. Hasil analisis AI **BUKAN** diagnosis medis.")

# --- FUNGSI AI (BACKEND) ---
def analyze_symptoms(symptoms):
    try:
        # PERBAIKAN: Menggunakan 'gemini-flash-latest'
        # Ini adalah alias ke model versi stabil yang kuotanya lebih aman
        model = genai.GenerativeModel('gemini-flash-latest')
        
        prompt = f"""
        Bertindaklah sebagai asisten medis virtual.
        Tugas: Analisis gejala berikut untuk triase awal.
        Gejala: "{symptoms}"
        
        Berikan respon singkat & jelas:
        1. **Dugaan Awal:** (2 kemungkinan)
        2. **Saran:** (Tindakan di rumah)
        3. **Rekomendasi:** (Perlu ke dokter/tidak?)
        
        Bahasa Indonesia. Tanpa resep obat.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        # Menangani error kuota 429 secara spesifik
        if "429" in str(e):
            return "⏳ **Kuota Habis Sementara.** Mohon tunggu 1 menit sebelum mencoba lagi (Batasan Akun Gratis)."
        return f"Error teknis: {e}"

# --- TAMPILAN UTAMA ---
st.subheader("Keluhan Kesehatan")
gejala = st.text_area("Jelaskan gejala:", height=100)

if st.button("🔍 Analisis"):
    if "GANTI" in API_KEY_RAHASIA:
        st.error("❌ Masukkan API Key dulu di kodingan.")
    elif not gejala:
        st.warning("⚠️ Isi gejala dulu.")
    else:
        with st.spinner('Sedang menganalisis...'):
            # Sedikit jeda untuk menghindari spam request
            time.sleep(1) 
            hasil = analyze_symptoms(gejala)
            
            if "Kuota Habis" in hasil:
                st.warning(hasil)
            else:
                st.success("Selesai")
                st.write(hasil)