import streamlit as st
import plotly.express as px
import pandas as pd

def show(db_manager):
    st.title("📊 Analitik Bank Soal")
    st.write("---")
    
    df = db_manager.get_all_questions()
    
    if df.empty:
        st.warning("Belum ada data soal di database. Sila lakukan proses generasi terlebih dahulu pada menu utama.")
        return

    # Ringkasan KPI Meter
    total_soal = len(df)
    st.metric(label="Total Soal Terdaftar di Database", value=f"{total_soal:,} Soal")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribusi per Mata Pelajaran")
        subject_counts = df['subject'].value_counts().reset_index()
        subject_counts.columns = ['Mata Pelajaran', 'Jumlah Soal']
        fig_sub = px.bar(subject_counts, x='Mata Pelajaran', y='Jumlah Soal', 
                         color='Mata Pelajaran', text_auto=True, template="plotly_white")
        st.plotly_chart(fig_sub, use_container_width=True)
        
    with col2:
        st.subheader("Distribusi Tingkat Kesulitan")
        diff_counts = df['difficulty'].value_counts().reset_index()
        diff_counts.columns = ['Tingkat Kesulitan', 'Jumlah Soal']
        fig_diff = px.pie(diff_counts, values='Jumlah Soal', names='Tingkat Kesulitan', 
                          hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_diff, use_container_width=True)
        
    st.write("---")
    st.subheader("Pencarian Bank Soal (Preview 100 Data Terkini)")
    st.dataframe(df.tail(100), use_container_width=True)