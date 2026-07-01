import streamlit as st
import pandas as pd
import plotly.express as px

# ==============================
# Konfigurasi
# ==============================

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard")

# ==============================
# Load Dataset
# ==============================

try:
    df = pd.read_excel("data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

except:

    df = pd.read_excel("Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

# ==============================
# Statistik
# ==============================

jumlah_data = len(df)

jumlah_kecamatan = df["Kecamatan"].nunique()

jumlah_tahun = df["Tahun"].nunique()

jumlah_kategori = df["Kondisi_Jalan"].nunique()

# ==============================
# Card
# ==============================

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Jumlah Data",
    jumlah_data
)

c2.metric(
    "Jumlah Kecamatan",
    jumlah_kecamatan
)

c3.metric(
    "Jumlah Tahun",
    jumlah_tahun
)

c4.metric(
    "Kategori Jalan",
    jumlah_kategori
)

st.divider()

# ==============================
# Grafik 1
# ==============================

col1,col2 = st.columns(2)

with col1:

    fig = px.pie(

        df,

        names="Kondisi_Jalan",

        hole=0.4,

        title="Distribusi Kondisi Jalan"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with col2:

    fig2 = px.histogram(

        df,

        x="Curah_Hujan_mm",

        nbins=20,

        title="Distribusi Curah Hujan"

    )

    st.plotly_chart(

        fig2,

        use_container_width=True

    )

st.divider()

# ==============================
# Grafik 2
# ==============================

col3,col4 = st.columns(2)

with col3:

    fig3 = px.box(

        df,

        y="Volume_Kendaraan_Harian",

        color="Kondisi_Jalan",

        title="Volume Kendaraan"

    )

    st.plotly_chart(

        fig3,

        use_container_width=True

    )

with col4:

    fig4 = px.scatter(

        df,

        x="Umur_Jalan_Tahun",

        y="Curah_Hujan_mm",

        color="Kondisi_Jalan",

        size="Panjang_Jalan_KM",

        hover_data=["Kecamatan"],

        title="Sebaran Data"

    )

    st.plotly_chart(

        fig4,

        use_container_width=True

    )

st.divider()

# ==============================
# Tabel Ringkasan
# ==============================

st.subheader("Ringkasan Dataset")

ringkasan = pd.DataFrame({

    "Jumlah Data":[jumlah_data],

    "Jumlah Kecamatan":[jumlah_kecamatan],

    "Jumlah Tahun":[jumlah_tahun],

    "Kategori":[jumlah_kategori]

})

st.dataframe(

    ringkasan,

    use_container_width=True

)

# ==============================
# Preview
# ==============================

st.subheader("Preview Dataset")

st.dataframe(

    df.head(10),

    use_container_width=True

)

st.divider()

st.success("Dashboard berhasil dimuat.")