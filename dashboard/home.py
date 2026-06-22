import streamlit as st

def show():
    st.title("🏛️ Beranda Berbasis AI Terdistribusi")
    st.write("---")
    
    st.markdown("""
    ### Selamat Datang di Edu-AI Distributed System!
    Sistem ini dirancang untuk merevolusi pembuatan bank soal adaptif di Indonesia dengan memanfaatkan **Komputasi Paralel dan Terdistribusi**.
    
    #### 🚀 Mengapa Menggunakan Komputasi Terdistribusi?
    Dalam skenario dunia nyata, ribuan guru di seluruh Indonesia sering kali membutuhkan bank soal pengayaan dan remedial dalam jumlah besar secara bersamaan. Pendekatan sekuensial tradisional akan memicu *bottleneck* performa. Proyek ini membuktikan bahwa pembagian beban kerja menggunakan **Ray Framework** mampu meningkatkan efisiensi waktu secara signifikan.
    
    #### 🛠️ Fitur Utama Sistem:
    1. **Generasi Soal Otomatis & Skala Besar:** Menghasilkan puluhan ribu soal dari 4 mata pelajaran utama (Matematika, IPA, Bahasa Indonesia, Bahasa Inggris).
    2. **Engine Adaptif:** Menentukan tingkat kesulitan soal (Mudah, Sedang, Sulit) secara otomatis berdasarkan profil aktivitas dan performa siswa.
    3. **Dashboard Monitoring Real-time:** Memantau metrik performa kluster, *throughput*, validasi, serta efisiensi beban kerja paralel.
    """)
    
    st.info("💡 Sila gunakan menu navigasi di bar samping (sidebar) untuk mulai mengeksplorasi fitur simulasi.")