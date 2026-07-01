import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(
    page_title="Prediksi",
    page_icon="🚧",
    layout="wide"
)

st.title("🚧 Prediksi Kondisi Infrastruktur Jalan")

# =====================================================
# Load Model
# =====================================================

try:
    model = joblib.load("model/random_forest.pkl")
    encoder_kecamatan = joblib.load("model/label_encoder.pkl")
    encoder_target = joblib.load("model/target_encoder.pkl")
except:
    st.error("Model belum tersedia.")
    st.stop()

# =====================================================
# Load Dataset
# =====================================================

try:
    df = pd.read_excel("data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")
except:
    df = pd.read_excel("Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

# =====================================================
# Form Input
# =====================================================

st.subheader("Masukkan Data")

col1,col2 = st.columns(2)

with col1:

    tahun = st.number_input(
        "Tahun",
        min_value=2020,
        max_value=2035,
        value=2025
    )

    kecamatan = st.selectbox(
        "Kecamatan",
        sorted(df["Kecamatan"].unique())
    )

    curah = st.number_input(
        "Curah Hujan (mm)",
        value=float(df["Curah_Hujan_mm"].mean())
    )

with col2:

    volume = st.number_input(
        "Volume Kendaraan Harian",
        value=int(df["Volume_Kendaraan_Harian"].mean())
    )

    umur = st.number_input(
        "Umur Jalan",
        value=int(df["Umur_Jalan_Tahun"].mean())
    )

    panjang = st.number_input(
        "Panjang Jalan (KM)",
        value=float(df["Panjang_Jalan_KM"].mean())
    )

# =====================================================
# Prediksi
# =====================================================

if st.button("🔍 Prediksi"):

    kode = encoder_kecamatan.transform([kecamatan])[0]

    data = pd.DataFrame({

        "Tahun":[tahun],
        "Kecamatan":[kode],
        "Curah_Hujan_mm":[curah],
        "Volume_Kendaraan_Harian":[volume],
        "Umur_Jalan_Tahun":[umur],
        "Panjang_Jalan_KM":[panjang]

    })

    hasil = model.predict(data)[0]

    probabilitas = model.predict_proba(data)[0]

    label = encoder_target.inverse_transform([hasil])[0]

    confidence = probabilitas.max()*100

    st.success(f"Hasil Prediksi : {label}")

    # ==========================
    # Gauge Confidence
    # ==========================

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=confidence,

        title={"text":"Confidence"},

        gauge={

            "axis":{"range":[0,100]}

        }

    ))

    st.plotly_chart(fig,use_container_width=True)

    # ==========================
    # Probabilitas
    # ==========================

    prob = pd.DataFrame({

        "Kategori":encoder_target.classes_,

        "Probabilitas":probabilitas*100

    })

    st.subheader("Probabilitas")

    st.dataframe(
        prob,
        use_container_width=True,
        hide_index=True
    )

    fig2 = px.bar(

        prob,

        x="Kategori",

        y="Probabilitas",

        text="Probabilitas",

        color="Kategori"

    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # ==========================
    # Simpan Riwayat
    # ==========================

    hasil_df = pd.DataFrame({

        "Tanggal":[pd.Timestamp.now()],

        "Tahun":[tahun],

        "Kecamatan":[kecamatan],

        "Curah_Hujan":[curah],

        "Volume":[volume],

        "Umur":[umur],

        "Panjang":[panjang],

        "Prediksi":[label],

        "Confidence":[confidence]

    })

    if os.path.exists("riwayat_prediksi.xlsx"):

        lama = pd.read_excel("riwayat_prediksi.xlsx")

        hasil_df = pd.concat(
            [lama,hasil_df],
            ignore_index=True
        )

    hasil_df.to_excel(
        "riwayat_prediksi.xlsx",
        index=False
    )

    st.success("Riwayat berhasil disimpan.")

    # ==========================
    # Download
    # ==========================

    csv = hasil_df.to_csv(index=False).encode()

    st.download_button(

        "⬇ Download Riwayat",

        csv,

        "riwayat_prediksi.csv",

        "text/csv"

    )