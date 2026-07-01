import os
import joblib
import pandas as pd

DATASET = "data/Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx"

MODEL_RF = "model/random_forest.pkl"
MODEL_DT = "model/decision_tree.pkl"

ENCODER = "model/label_encoder.pkl"
TARGET = "model/target_encoder.pkl"

def load_dataset():
    return pd.read_excel(DATASET)

def load_rf():
    return joblib.load(MODEL_RF)

def load_dt():
    return joblib.load(MODEL_DT)

def load_encoder():
    return joblib.load(ENCODER)

def load_target():
    return joblib.load(TARGET)

def cek_model():
    return (
        os.path.exists(MODEL_RF)
        and os.path.exists(MODEL_DT)
        and os.path.exists(ENCODER)
        and os.path.exists(TARGET)
    )