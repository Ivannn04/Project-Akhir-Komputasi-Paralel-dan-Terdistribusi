import streamlit as st
import ray
import pandas as pd
import plotly.express as px

# Impor infrastruktur inti dari sistem terdistribusi
from database.sqlite_manager import SQLiteManager
from core.scheduler import Scheduler
from benchmark.speedup_test import BenchmarkEngine

# Impor modul visualisasi dashboard dari folder /dashboard
from dashboard import home
from dashboard import monitoring
from dashboard import analytics

# Inisialisasi Database Lokal dan Mesin Penjadwalan Tugas (Scheduler)
db = SQLiteManager()
scheduler = Scheduler(db)

# Mengatur konfigurasi halaman utama aplikasi Streamlit
st.set_page_config(
    page_title="Edu-AI Distributed System", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# Struktur Navigasi Menu pada Sidebar
st.sidebar.title("🏛️ Kontrol Sistem")
menu = st.sidebar.radio(
    "Pilih Menu Navigasi:", 
    ["Home", "Generate Questions", "Monitoring & Benchmark", "Question Bank & Analytics"]
)

# ----------------------------------------------------------------------
# 1. HALAMAN UTAMA (HOME)
# ----------------------------------------------------------------------
if menu == "Home":
    home.show()

# ----------------------------------------------------------------------
# 2. HALAMAN GENERASI SOAL (SIMULASI SKALA BESAR)
# ----------------------------------------------------------------------
elif menu == "Generate Questions":
    st.title("🚀 Simulasi Generasi Soal Skala Besar")
    st.write("Hubungkan parameter permintaan guru langsung ke dalam kluster komputasi terdistribusi Ray.")
    st.write("---")
    
    col_param, col_info = st.columns([2, 1])
    
    with col_param:
        subject = st.selectbox(
            "Pilih Mata Pelajaran:", 
            ["Matematika", "IPA", "Bahasa Indonesia", "Bahasa Inggris"]
        )
        total = st.number_input(
            "Target Jumlah Soal yang Ingin Di-generate:", 
            min_value=100, 
            max_value=100000, 
            value=1000, 
            step=100
        )
        workers = st.slider(
            "Alokasikan Jumlah Worker Node (Core Terdistribusi):", 
            min_value=1, 
            max_value=16, 
            value=4
        )
        
        tombol_eksekusi = st.button("Mulai Generasi Distribusi (Scatter-Gather)")

    with col_info:
        st.markdown("""
        ### 💡 Petunjuk Beban Kerja
        * **100 - 1.000 Soal:** Pengujian skala ringan.
        * **5.000 - 10.000 Soal:** Pengujian skala menengah.
        * **> 50.000 Soal:** Simulasi beban puncak nasional (*stress test*).
        """)
    
    if tombol_eksekusi:
        with st.spinner("Ray Cluster sedang mendistribusikan tugas ke Worker Nodes..."):
            # Mengeksekusi Map-Reduce Job melalui scheduler
            df, t_exec = scheduler.run_distributed_job(subject, total, workers)
            
            if not df.empty:
                success_rate = (len(df) / total) * 100
                
                st.success(f"🎉 Berhasil memproses data! {len(df)} soal divalidasi dan disimpan dalam {t_exec:.4f} detik.")
                
                # Menampilkan KPI internal pasca-proses
                c1, c2 = st.columns(2)
                c1.metric(label="Validation Success Rate", value=f"{success_rate:.2f}%")
                c2.metric(label="Throughput Sistem", value=f"{int(len(df)/t_exec):,} soal/detik")
                
                st.write("### 📄 Preview 10 Data Pertama Hasil Gabungan (Aggregator)")
                st.dataframe(df.head(10), use_container_width=True)
            else:
                st.error("Proses gagal atau seluruh data tersaring oleh Validator otomatis.")

# ----------------------------------------------------------------------
# 3. HALAMAN PEMANTAUAN KLUSTER & BENCHMARK METRICS
# ----------------------------------------------------------------------
elif menu == "Monitoring & Benchmark":
    # Menampilkan visualisasi performa statis/dinamis yang didelegasikan ke monitoring.py
    monitoring.show(db)
    
    st.write("---")
    st.subheader("🏋️ Jalankan Uji Stress Test Mandiri")
    st.write("Uji langsung performa CPU Anda menggunakan skenario 1, 2, 4, dan 8 Worker secara berurutan.")
    
    if st.button("Mulai Pengujian Stress Test (5.000 Soal)"):
        with st.spinner("Kluster sedang melakukan perhitungan kalkulasi Hukum Amdahl..."):
            bench = BenchmarkEngine()
            results = bench.run_benchmark(5000)
            df_bench = pd.DataFrame(results)
            
            st.write("### 📈 Hasil Kalkulasi Riil Hukum Amdahl")
            st.dataframe(df_bench, use_container_width=True)
            
            # Memperbarui grafik kurva speedup secara instan di layar
            fig = px.line(
                df_bench.sort_values(by='workers'), 
                x="workers", 
                y="speedup", 
                markers=True, 
                title="Kurva Akselerasi Sistem (Speedup Curve)",
                labels={"workers": "Jumlah Worker Node", "speedup": "Faktor Speedup"}
            )
            st.plotly_chart(fig, use_container_width=True)
            st.rerun() # Refresh halaman untuk menarik perubahan metrik terbaru ke panel monitoring

# ----------------------------------------------------------------------
# 4. HALAMAN ANALITIK & DATABASE SOAL
# ----------------------------------------------------------------------
elif menu == "Question Bank & Analytics":
    # Mendelegasikan logika visualisasi sebaran distribusi data soal ke analytics.py
    analytics.show(db)