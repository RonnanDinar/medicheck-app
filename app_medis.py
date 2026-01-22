import streamlit as st
import google.generativeai as genai
import time

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="MediCheck AI", page_icon="🏥", layout="centered")

# --- KONFIGURASI API KEY (VIA SECRETS) ---
# Bagian ini khusus untuk Deploy. Dia mencari kunci di "Brankas" Streamlit.
try:
    # Mengambil kunci bernama 'GOOGLE_API_KEY' dari secrets
    api_key = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
except FileNotFoundError:
    # Error ini muncul jika dijalankan di Laptop tapi belum punya file secrets.toml
    st.error("⚠️ File secrets.toml tidak ditemukan di laptop Anda.")
    st.stop()
except KeyError:
    # Error ini muncul jika di Streamlit Cloud belum setting Secrets
    st.error("⚠️ API Key belum diatur! Mohon masukkan 'GOOGLE_API_KEY' di menu Advanced Settings -> Secrets.")
    st.stop()

# --- CSS & JUDUL ---
st.markdown("""<style>.stAlert { border-radius: 10px; }</style>""", unsafe_allow_html=True)
st.title("🏥 MediCheck AI: Analisis Gejala")
st.warning("⚠️ **Disclaimer:** Aplikasi ini hanya untuk simulasi/edukasi. Hasil analisis AI **BUKAN** diagnosis medis profesional.")

# --- FUNGSI AI (BACKEND) ---
def analyze_symptoms(symptoms):
    try:
        # Menggunakan alias model stabil agar aman dari limit kuota
        model = genai.GenerativeModel('gemini-flash-latest')
        
        prompt = f"""
        Bertindaklah sebagai asisten medis virtual.
        Tugas: Analisis gejala berikut untuk triase awal.
        Gejala: "{symptoms}"
        
        Berikan respon singkat:
        1. **Dugaan Awal:** (2 kemungkinan)
        2. **Saran:** (Tindakan di rumah)
        3. **Rekomendasi:** (Perlu ke dokter/tidak?)
        
        Bahasa Indonesia. Tanpa resep obat.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        if "429" in str(e):
             return "⏳ **Kuota Habis.** Mohon tunggu 1 menit lagi."
        return f"Error teknis: {e}"

# --- TAMPILAN UTAMA ---
st.subheader("Keluhan Kesehatan")
gejala = st.text_area("Jelaskan gejala:", height=100)

if st.button("🔍 Analisis"):
    if not gejala:
        st.warning("⚠️ Mohon isi gejala terlebih dahulu.")
    else:
        with st.spinner('Sedang menganalisis...'):
            time.sleep(1) # Jeda sedikit biar aman
            hasil = analyze_symptoms(gejala)
            st.success("Selesai")
            st.write(hasil)
