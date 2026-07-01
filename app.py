import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Prediksi Infrastruktur Jalan",
    page_icon="🚧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOAD CSS
# ==========================================

try:
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except:
    pass

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    try:
        st.image("assets/logo.png", width=180)
    except:
        st.write("🚧")

    st.title("Prediksi Jalan")

    st.markdown("---")

    st.success("Machine Learning")

    st.write("✅ Decision Tree")
    st.write("✅ Random Forest")

    st.markdown("---")

    st.info(
        """
Menu Aplikasi

🏠 Dashboard

📁 Dataset

🤖 Training Model

🔍 Prediksi

📊 Evaluasi

ℹ️ Tentang
"""
    )

    st.markdown("---")

    st.caption("Versi 1.0")

# ==========================================
# HALAMAN UTAMA
# ==========================================

st.title("🚧 Sistem Prediksi Kondisi Infrastruktur Jalan")

st.markdown(
"""
Selamat datang pada aplikasi **Prediksi Kondisi Infrastruktur Jalan**
menggunakan algoritma **Decision Tree** dan **Random Forest**.

Aplikasi ini dibuat untuk membantu melakukan prediksi kondisi jalan
berdasarkan data:

- Tahun
- Kecamatan
- Curah Hujan
- Volume Kendaraan Harian
- Umur Jalan
- Panjang Jalan

Gunakan menu di sebelah kiri untuk mulai menggunakan aplikasi.
"""
)

st.divider()

# ==========================================
# FITUR
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        """
### 📂 Dataset

Melihat dataset penelitian.
"""
    )

with col2:
    st.success(
        """
### 🤖 Training

Melatih model Decision Tree dan Random Forest.
"""
    )

with col3:
    st.warning(
        """
### 🔍 Prediksi

Melakukan prediksi kondisi jalan.
"""
    )

st.divider()

st.subheader("Alur Sistem")

st.markdown(
"""
1. Buka halaman **Dataset**
2. Periksa data penelitian
3. Jalankan **Training Model**
4. Buka halaman **Prediksi**
5. Masukkan data jalan
6. Klik tombol **Prediksi**
7. Lihat hasil prediksi
8. Buka halaman **Evaluasi** untuk melihat performa model
"""
)

st.divider()

st.subheader("Algoritma yang Digunakan")

c1, c2 = st.columns(2)

with c1:
    st.metric(
        "Decision Tree",
        "Aktif"
    )

with c2:
    st.metric(
        "Random Forest",
        "Aktif"
    )

st.divider()

st.caption(
    "© 2026 | Sistem Prediksi Kondisi Infrastruktur Jalan | Teknik Informatika | Universitas Nusa Putra"
)