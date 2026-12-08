import streamlit as st
import pandas as pd
import numpy as np

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="FISTER Simulation",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ FISTER SIMULATION DASHBOARD")
st.caption("Dashboard Simulasi Fisika Terapan")

tab1, tab2 = st.tabs([
    "🌊 Mekanika Fluida",
    "〰️ Getaran dan Gelombang"
])

# =========================
# TAB 1: MEKANIKA FLUIDA
# =========================
with tab1:
    st.header("Analisis Aliran Fluida")
    st.write(
        "Simulasi pengaruh diameter pipa terhadap debit "
        "dan kecepatan aliran air."
    )

    data_pipa = pd.DataFrame({
        "Diameter (mm)": [10, 15, 20, 25, 30],
        "Volume (liter)": [1, 1, 1, 1, 1],
        "Waktu (s)": [15, 10, 7, 5, 4]
    })

    st.subheader("Input Data")
    edited_pipa = st.data_editor(
        data_pipa,
        num_rows="dynamic",
        use_container_width=True,
        key="pipa"
    )

    if st.button("Jalankan Simulasi Fluida"):
        if edited_pipa.empty:
            st.error("Masukkan data terlebih dahulu.")
        elif (
            edited_pipa.isnull().any().any()
            or (edited_pipa <= 0).any().any()
        ):
            st.error("Semua nilai harus lebih besar dari nol.")
        else:
            hasil = edited_pipa.copy()

            diameter_m = hasil["Diameter (mm)"] / 1000
            volume_m3 = hasil["Volume (liter)"] / 1000
            waktu_s = hasil["Waktu (s)"]

            luas = np.pi * diameter_m**2 / 4
            debit_m3_s = volume_m3 / waktu_s
            kecepatan = debit_m3_s / luas

            hasil["Luas Penampang (m²)"] = luas
            hasil["Debit (L/s)"] = debit_m3_s * 1000
            hasil["Kecepatan (m/s)"] = kecepatan

            st.subheader("Hasil Simulasi")
            col1, col2 = st.columns(2)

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

            st.dataframe(hasil.round(5), use_container_width=True)

            grafik1, grafik2 = st.columns(2)

            with grafik1:
                st.write("Diameter terhadap Debit")
                st.line_chart(
                    hasil.set_index("Diameter (mm)")["Debit (L/s)"]
                )

            with grafik2:
                st.write("Diameter terhadap Kecepatan")
                st.line_chart(
                    hasil.set_index("Diameter (mm)")["Kecepatan (m/s)"]
                )

            st.download_button(
                "Download Hasil CSV",
                hasil.to_csv(index=False).encode("utf-8"),
                "hasil_analisis_pipa.csv",
                "text/csv"
            )

# =========================
# TAB 2: GETARAN DAN GELOMBANG
# =========================
with tab2:
    st.header("Analisis Getaran Senar")
    st.write(
        "Simulasi pengaruh tegangan senar terhadap frekuensi "
        "bunyi yang dihasilkan."
    )

    data_senar = pd.DataFrame({
        "Tegangan (N)": [40, 45, 50, 55, 60],
        "Panjang (m)": [0.65, 0.65, 0.65, 0.65, 0.65],
        "Massa Linear (kg/m)": [0.001, 0.001, 0.001, 0.001, 0.001],
        "Frekuensi Ukur (Hz)": [155, 165, 175, 185, 195]
    })

    st.subheader("Input Data")
    edited_senar = st.data_editor(
        data_senar,
        num_rows="dynamic",
        use_container_width=True,
        key="senar"
    )

    if st.button("Jalankan Simulasi Getaran"):
        if edited_senar.empty:
            st.error("Masukkan data terlebih dahulu.")
        elif (
            edited_senar.isnull().any().any()
            or (edited_senar <= 0).any().any()
        ):
            st.error("Semua nilai harus lebih besar dari nol.")
        else:
            hasil_senar = edited_senar.copy()

            tegangan = hasil_senar["Tegangan (N)"]
            panjang = hasil_senar["Panjang (m)"]
            massa_linear = hasil_senar["Massa Linear (kg/m)"]
            frekuensi_ukur = hasil_senar["Frekuensi Ukur (Hz)"]

            frekuensi_teori = (
                1 / (2 * panjang)
            ) * np.sqrt(tegangan / massa_linear)

            error = (
                abs(frekuensi_ukur - frekuensi_teori)
                / frekuensi_teori
            ) * 100

            hasil_senar["Frekuensi Teori (Hz)"] = frekuensi_teori
            hasil_senar["Error (%)"] = error

            st.subheader("Hasil Simulasi")
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Rata-rata Frekuensi Teori",
                    f"{frekuensi_teori.mean():.2f} Hz"
                )

            with col2:
                st.metric(
                    "Rata-rata Error",
                    f"{error.mean():.2f}%"
                )

            st.dataframe(hasil_senar.round(4), use_container_width=True)

            st.subheader("Grafik Frekuensi")
            grafik = hasil_senar.set_index("Tegangan (N)")[
                ["Frekuensi Teori (Hz)", "Frekuensi Ukur (Hz)"]
            ]
            st.line_chart(grafik)

            st.download_button(
                "Download Hasil CSV",
                hasil_senar.to_csv(index=False).encode("utf-8"),
                "hasil_analisis_senar.csv",
                "text/csv"
            )

st.divider()
st.caption("FISTER Simulation | Python + Streamlit")
