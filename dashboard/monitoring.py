import streamlit as st
import plotly.express as px
import pandas as pd
import ray

def show(db_manager):
    st.title("🖥️ Pemantauan Kluster & Metrik Performa")
    st.write("---")
    
    # Status Kluster Ray
    st.subheader("Status Kluster Komputasi (Ray Cluster)")
    if ray.is_initialized():
        nodes = ray.nodes()
        st.success(f"Kluster Ray Aktif dengan {len(nodes)} Node Kontrol.")
        
        # Ekstrak data kapasitas internal node
        cluster_resources = ray.cluster_resources()
        available_cpus = cluster_resources.get("CPU", 0)
        st.info(f"Kapasitas CPU Kluster yang Terdeteksi: {available_cpus} Core/Worker Thread")
    else:
        st.error("Kluster Ray belum diinisialisasi atau tidak aktif.")

    st.write("---")
    st.subheader("Grafik Analisis Hukum Amdahl (Speedup & Efisiensi)")
    
    df_metrics = db_manager.get_metrics()
    
    if df_metrics.empty:
        st.warning("Belum ada data metrik benchmark di database. Sila jalankan pengujian benchmark pada menu utama.")
        return

    # Tampilkan tabel metrik historis
    st.dataframe(df_metrics, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_speedup = px.line(df_metrics.sort_values(by='worker_count'), 
                              x='worker_count', y='speedup', markers=True,
                              title="Kurva Speedup vs Jumlah Worker",
                              labels={"worker_count": "Jumlah Worker", "speedup": "Faktor Speedup"})
        st.plotly_chart(fig_speedup, use_container_width=True)
        
    with col2:
        fig_efficiency = px.bar(df_metrics.sort_values(by='worker_count'), 
                                x='worker_count', y='efficiency',
                                title="Efisiensi Pemanfaatan Sumber Daya Core",
                                labels={"worker_count": "Jumlah Worker", "efficiency": "Tingkat Efisiensi"})
        st.plotly_chart(fig_efficiency, use_container_width=True)