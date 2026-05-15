import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("insurance_data.csv")

# Encoding categorical columns

categorical_cols = [
    "City",
    "Occupation",
    "Vehicle_Type",
    "Medical_Condition"
]

encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# Features

X = df[[
    "City",
    "Occupation",
    "Age",
    "Annual_Income",
    "Vehicle_Type",
    "Vehicle_Age",
    "Medical_Condition",
    "Driving_Experience",
    "Previous_Claims"
]]

# Target

y = df["Risk_Level"]

# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Save model + encoders

joblib.dump(model, "insurance_model.pkl")
joblib.dump(encoders, "encoders.pkl")

print("Model and Encoders Saved Successfully")