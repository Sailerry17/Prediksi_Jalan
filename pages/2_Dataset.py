import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dataset",
    page_icon="📁",
    layout="wide"
)

st.title("📁 Dataset Infrastruktur Jalan")

# ==========================================
# LOAD DATASET
# ==========================================

try:
    df = pd.read_excel("data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")
except:
    df = pd.read_excel("Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

# ==========================================
# SIDEBAR FILTER
# ==========================================

st.sidebar.header("Filter Dataset")

tahun = st.sidebar.multiselect(
    "Pilih Tahun",
    options=sorted(df["Tahun"].unique()),
    default=sorted(df["Tahun"].unique())
)

kecamatan = st.sidebar.multiselect(
    "Pilih Kecamatan",
    options=sorted(df["Kecamatan"].unique()),
    default=sorted(df["Kecamatan"].unique())
)

# ==========================================
# FILTER DATA
# ==========================================

df_filter = df[
    (df["Tahun"].isin(tahun)) &
    (df["Kecamatan"].isin(kecamatan))
]

# ==========================================
# STATISTIK
# ==========================================

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Jumlah Data",
    len(df_filter)
)

c2.metric(
    "Jumlah Kecamatan",
    df_filter["Kecamatan"].nunique()
)

c3.metric(
    "Rata-rata Curah Hujan",
    f"{df_filter['Curah_Hujan_mm'].mean():.2f}"
)

c4.metric(
    "Rata-rata Volume",
    f"{df_filter['Volume_Kendaraan_Harian'].mean():.0f}"
)

st.divider()

# ==========================================
# SEARCH
# ==========================================

search = st.text_input(
    "🔍 Cari Kecamatan"
)

if search:

    df_filter = df_filter[
        df_filter["Kecamatan"].str.contains(
            search,
            case=False
        )
    ]

# ==========================================
# DATASET
# ==========================================

st.subheader("Dataset")

st.dataframe(
    df_filter,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# DOWNLOAD
# ==========================================

csv = df_filter.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download CSV",
    csv,
    "dataset.csv",
    "text/csv"
)

# ==========================================
# GRAFIK
# ==========================================

st.divider()

col1,col2 = st.columns(2)

with col1:

    fig = px.histogram(
        df_filter,
        x="Kondisi_Jalan",
        color="Kondisi_Jalan",
        title="Distribusi Kondisi Jalan"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig2 = px.scatter(
        df_filter,
        x="Curah_Hujan_mm",
        y="Volume_Kendaraan_Harian",
        color="Kondisi_Jalan",
        hover_name="Kecamatan",
        title="Curah Hujan vs Volume Kendaraan"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==========================================
# DATA INFO
# ==========================================

st.divider()

st.subheader("Informasi Dataset")

info = pd.DataFrame({
    "Kolom": df.columns,
    "Tipe Data": df.dtypes.astype(str)
})

st.dataframe(
    info,
    use_container_width=True,
    hide_index=True
)

st.success("Dataset berhasil dimuat.")