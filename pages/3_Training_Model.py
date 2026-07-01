import streamlit as st
import pandas as pd
import joblib
import time

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

import plotly.express as px

st.set_page_config(
    page_title="Training Model",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Training Model")

# ===================================
# Load Dataset
# ===================================

try:
    df = pd.read_excel("data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")
except:
    df = pd.read_excel("Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx")

df = df.dropna()

# ===================================
# Informasi Dataset
# ===================================

st.subheader("Informasi Dataset")

c1,c2,c3 = st.columns(3)

c1.metric("Jumlah Data",len(df))
c2.metric("Jumlah Fitur",6)
c3.metric("Target",df["Kondisi_Jalan"].nunique())

st.divider()

# ===================================
# Tombol Training
# ===================================

if st.button("🚀 Mulai Training"):

    progress = st.progress(0)

    status = st.empty()

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i+1)

    status.info("Melakukan preprocessing...")

    # Encode Kecamatan
    enc_kec = LabelEncoder()
    df["Kecamatan"] = enc_kec.fit_transform(df["Kecamatan"])

    # Encode Target
    enc_target = LabelEncoder()
    df["Kondisi_Jalan"] = enc_target.fit_transform(df["Kondisi_Jalan"])

    # Feature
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

    X_train,X_test,y_train,y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    with st.spinner("Training Decision Tree..."):

        dt = DecisionTreeClassifier(
            random_state=42
        )

        dt.fit(X_train,y_train)

    with st.spinner("Training Random Forest..."):

        rf = RandomForestClassifier(
            n_estimators=200,
            random_state=42
        )

        rf.fit(X_train,y_train)

    pred_dt = dt.predict(X_test)
    pred_rf = rf.predict(X_test)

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

    st.success("Training selesai.")

    st.subheader("Hasil Evaluasi")

    st.dataframe(
        hasil,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        hasil,
        x="Algoritma",
        y="Accuracy",
        color="Algoritma",
        text="Accuracy",
        title="Perbandingan Accuracy"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Classification Report

    st.subheader("Classification Report Random Forest")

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

    # Feature Importance

    st.subheader("Feature Importance")

    importance = pd.DataFrame({

        "Feature":X.columns,

        "Importance":rf.feature_importances_

    })

    importance = importance.sort_values(
        "Importance",
        ascending=False
    )

    fig2 = px.bar(

        importance,

        x="Importance",

        y="Feature",

        orientation="h",

        text="Importance"

    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Simpan Model

    joblib.dump(
        rf,
        "model/random_forest.pkl"
    )

    joblib.dump(
        dt,
        "model/decision_tree.pkl"
    )

    joblib.dump(
        enc_kec,
        "model/label_encoder.pkl"
    )

    joblib.dump(
        enc_target,
        "model/target_encoder.pkl"
    )

    st.success("Model berhasil disimpan.")