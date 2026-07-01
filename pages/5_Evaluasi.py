import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    classification_report
)

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# ===================================
# CONFIG
# ===================================

st.set_page_config(
    page_title="Evaluasi Model",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Evaluasi Model Machine Learning")

# ===================================
# LOAD DATA
# ===================================

try:
    df = pd.read_excel("data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")
except:
    df = pd.read_excel("Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

df = df.dropna()

# ===================================
# ENCODING
# ===================================

enc_kecamatan = LabelEncoder()
df["Kecamatan"] = enc_kecamatan.fit_transform(df["Kecamatan"])

enc_target = LabelEncoder()
df["Kondisi_Jalan"] = enc_target.fit_transform(df["Kondisi_Jalan"])

# ===================================
# FEATURE
# ===================================

X = df[
    [
        "Tahun",
        "Kecamatan",
        "Curah_Hujan_mm",
        "Volume_Kendaraan_Harian",
        "Umur_Jalan_Tahun",
        "Panjang_Jalan_KM"
    ]
]

y = df["Kondisi_Jalan"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ===================================
# LOAD MODEL
# ===================================

dt = joblib.load("model/decision_tree.pkl")
rf = joblib.load("model/random_forest.pkl")

# ===================================
# PREDIKSI
# ===================================

pred_dt = dt.predict(X_test)
pred_rf = rf.predict(X_test)

# ===================================
# METRIK
# ===================================

hasil = pd.DataFrame({

    "Algoritma":[
        "Decision Tree",
        "Random Forest"
    ],

    "Accuracy":[
        accuracy_score(y_test,pred_dt),
        accuracy_score(y_test,pred_rf)
    ],

    "Precision":[
        precision_score(y_test,pred_dt,average="weighted"),
        precision_score(y_test,pred_rf,average="weighted")
    ],

    "Recall":[
        recall_score(y_test,pred_dt,average="weighted"),
        recall_score(y_test,pred_rf,average="weighted")
    ],

    "F1 Score":[
        f1_score(y_test,pred_dt,average="weighted"),
        f1_score(y_test,pred_rf,average="weighted")
    ]

})

st.subheader("Perbandingan Model")

st.dataframe(
    hasil,
    use_container_width=True,
    hide_index=True
)

# ===================================
# GRAFIK
# ===================================

fig = px.bar(
    hasil,
    x="Algoritma",
    y=["Accuracy","Precision","Recall","F1 Score"],
    barmode="group",
    title="Perbandingan Performa Model"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ===================================
# CONFUSION MATRIX
# ===================================

st.subheader("Confusion Matrix Random Forest")

cm = confusion_matrix(y_test,pred_rf)

fig2,ax = plt.subplots(figsize=(6,6))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=enc_target.classes_
)

disp.plot(ax=ax)

st.pyplot(fig2)

# ===================================
# CLASSIFICATION REPORT
# ===================================

st.subheader("Classification Report")

report = classification_report(
    y_test,
    pred_rf,
    target_names=enc_target.classes_,
    output_dict=True
)

report_df = pd.DataFrame(report).transpose()

st.dataframe(
    report_df,
    use_container_width=True
)

# ===================================
# FEATURE IMPORTANCE
# ===================================

st.subheader("Feature Importance")

importance = pd.DataFrame({

    "Feature":X.columns,

    "Importance":rf.feature_importances_

})

importance = importance.sort_values(
    "Importance",
    ascending=False
)

fig3 = px.bar(
    importance,
    x="Importance",
    y="Feature",
    orientation="h",
    text="Importance",
    title="Feature Importance Random Forest"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ===================================
# MODEL TERBAIK
# ===================================

terbaik = hasil.sort_values(
    "Accuracy",
    ascending=False
).iloc[0]

st.success(
    f"""
Model Terbaik

Algoritma : {terbaik['Algoritma']}

Accuracy : {terbaik['Accuracy']:.2%}
"""
)

# ===================================
# DOWNLOAD
# ===================================

csv = hasil.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Hasil Evaluasi",
    csv,
    "hasil_evaluasi.csv",
    "text/csv"
)