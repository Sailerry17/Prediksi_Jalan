import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# ===============================
# Membaca Dataset
# ===============================

df = pd.read_excel(
    "Dataset_Jalan_Kabupaten_Sukabumi_300_Data.xlsx"
)

print(df.head())

# ===============================
# Hapus Data Kosong
# ===============================

df = df.dropna()

# ===============================
# Encode Kecamatan
# ===============================

encoder = LabelEncoder()

df["Kecamatan"] = encoder.fit_transform(df["Kecamatan"])

# ===============================
# Encode Target
# ===============================

target = LabelEncoder()

df["Kondisi_Jalan"] = target.fit_transform(
    df["Kondisi_Jalan"]
)

# ===============================
# Feature
# ===============================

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

# ===============================

X_train,X_test,y_train,y_test = train_test_split(
X,
y,
test_size=0.2,
random_state=42
)

# ===============================
# Decision Tree
# ===============================

dt = DecisionTreeClassifier(
random_state=42
)

dt.fit(X_train,y_train)

pred_dt = dt.predict(X_test)

# ===============================
# Random Forest
# ===============================

rf = RandomForestClassifier(
n_estimators=200,
random_state=42
)

rf.fit(X_train,y_train)

pred_rf = rf.predict(X_test)

# ===============================
# Evaluasi
# ===============================

print()

print("Decision Tree")

print("Accuracy :",accuracy_score(y_test,pred_dt))

print("Precision :",precision_score(y_test,pred_dt,average="weighted"))

print("Recall :",recall_score(y_test,pred_dt,average="weighted"))

print("F1 :",f1_score(y_test,pred_dt,average="weighted"))

print()

print("Random Forest")

print("Accuracy :",accuracy_score(y_test,pred_rf))

print("Precision :",precision_score(y_test,pred_rf,average="weighted"))

print("Recall :",recall_score(y_test,pred_rf,average="weighted"))

print("F1 :",f1_score(y_test,pred_rf,average="weighted"))

# ===============================
# Simpan Model
# ===============================

joblib.dump(dt,"model/decision_tree.pkl")

joblib.dump(rf,"model/random_forest.pkl")

joblib.dump(encoder,"model/label_encoder.pkl")

joblib.dump(target,"model/target_encoder.pkl")

joblib.dump(list(X.columns),"model/feature_columns.pkl")

print()

print("Model berhasil disimpan")