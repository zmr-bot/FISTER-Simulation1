
import streamlit as st
import pandas as pd
import numpy as np

# KONFIGURASI
st.set_page_config(
    page_title="FISTER Simulation",
    page_icon="🌊",
    layout="wide"
)

st.title("FISTER SIMULATION DASHBOARD")
st.subheader("Simulasi Mekanika Fluida")
st.write(
    "Analisis pengaruh variasi diameter pipa "
    "terhadap debit dan kecepatan aliran air."
)

st.divider()

# DATA INPUT
st.header("1. Input Data")

data_awal = pd.DataFrame({
    "Diameter (mm)": [10, 15, 20, 25, 30],
    "Volume (liter)": [1, 1, 1, 1, 1],
    "Waktu (s)": [15, 10, 7, 5, 4]
})

data = st.data_editor(
    data_awal,
    num_rows="dynamic",
    use_container_width=True
)

# TOMBOL SIMULASI
if st.button("Jalankan Simulasi", type="primary"):

    if data.empty:
        st.error("Masukkan data terlebih dahulu.")

    elif data.isnull().any().any() or (data <= 0).any().any():
        st.error("Semua nilai harus lebih besar dari nol.")

    else:
        hasil = data.copy()

        # KONVERSI SATUAN
        diameter = hasil["Diameter (mm)"] / 1000
        volume = hasil["Volume (liter)"] / 1000
        waktu = hasil["Waktu (s)"]

        # PERHITUNGAN
        luas = np.pi * diameter**2 / 4
        debit = volume / waktu
        kecepatan = debit / luas

        hasil["Luas Penampang (m2)"] = luas
        hasil["Debit (L/s)"] = debit * 1000
        hasil["Kecepatan (m/s)"] = kecepatan

        st.divider()
        st.header("2. Hasil Simulasi")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Rata-rata Debit",
                f"{hasil['Debit (L/s)'].mean():.4f} L/s"
            )

        with col2:
            st.metric(
                "Rata-rata Kecepatan",
                f"{hasil['Kecepatan (m/s)'].mean():.4f} m/s"
            )

        with col3:
            st.metric(
                "Jumlah Data",
                f"{len(hasil)}"
            )

        st.subheader("Tabel Hasil Perhitungan")
        st.dataframe(
            hasil.round(5),
            use_container_width=True
        )

        # GRAFIK
        st.divider()
        st.header("3. Grafik Hasil Simulasi")

        grafik1, grafik2 = st.columns(2)

        with grafik1:
            st.subheader("Diameter terhadap Debit")
            st.line_chart(
                hasil.set_index("Diameter (mm)")["Debit (L/s)"]
            )

        with grafik2:
            st.subheader("Diameter terhadap Kecepatan")
            st.line_chart(
                hasil.set_index("Diameter (mm)")["Kecepatan (m/s)"]
            )

        # DOWNLOAD
        st.divider()

        st.download_button(
            label="Download Hasil Simulasi CSV",
            data=hasil.to_csv(index=False).encode("utf-8"),
            file_name="hasil_analisis_pipa.csv",
            mime="text/csv"
        )

st.divider()
st.caption("FISTER Simulation | Mekanika Fluida | Python + Streamlit")
