"""
model.py - House Price Prediction Model Training Script
This script loads the dataset, preprocesses it, trains a Random Forest
Regression model, evaluates it, and saves it using pickle.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import pickle
import json
import os

# ─────────────────────────────────────────────
# 1. Load Dataset
# ─────────────────────────────────────────────
def load_data(filepath="dataset.csv"):
    df = pd.read_csv(filepath)
    print(f"✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(df.head())
    return df

# ─────────────────────────────────────────────
# 2. Preprocess Data
# ─────────────────────────────────────────────
def preprocess(df):
    # Drop rows with missing values
    df = df.dropna()

    # Encode 'city' and 'locality' using LabelEncoder
    city_encoder = LabelEncoder()
    locality_encoder = LabelEncoder()

    df['city_encoded'] = city_encoder.fit_transform(df['city'])
    df['locality_encoded'] = locality_encoder.fit_transform(df['locality'])

    # Features and target
    X = df[['city_encoded', 'locality_encoded', 'area', 'bhk', 'bathroom']]
    y = df['price']

    print(f"✅ Preprocessing complete. Features: {X.shape}, Target: {y.shape}")
    return X, y, city_encoder, locality_encoder, df

# ─────────────────────────────────────────────
# 3. Train Model
# ─────────────────────────────────────────────
def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Random Forest performs better on this kind of data
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"✅ Model trained!")
    print(f"   MAE  : ₹ {mae:,.0f}")
    print(f"   R²   : {r2:.4f} ({r2*100:.1f}% accuracy)")

    return model, r2, mae

# ─────────────────────────────────────────────
# 4. Save Model and Encoders
# ─────────────────────────────────────────────
def save_artifacts(model, city_encoder, locality_encoder, df, r2, mae):
    # Save model
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)

    # Save encoders
    with open("city_encoder.pkl", "wb") as f:
        pickle.dump(city_encoder, f)

    with open("locality_encoder.pkl", "wb") as f:
        pickle.dump(locality_encoder, f)

    # Save city → locality mapping for dynamic dropdowns
    city_locality_map = (
        df.groupby("city")["locality"]
        .apply(lambda x: sorted(x.unique().tolist()))
        .to_dict()
    )
    with open("city_locality_map.json", "w") as f:
        json.dump(city_locality_map, f, indent=2)

    # Save model metrics
    metrics = {
        "r2_score": round(r2 * 100, 1),
        "mae": int(mae),
        "model_type": "Random Forest Regressor",
        "n_estimators": 100
    }
    with open("model_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print("✅ All artifacts saved:")
    print("   model.pkl, city_encoder.pkl, locality_encoder.pkl")
    print("   city_locality_map.json, model_metrics.json")

# ─────────────────────────────────────────────
# 5. Main
# ─────────────────────────────────────────────
if __name__ == "__main__":
    df = load_data("dataset.csv")
    X, y, city_enc, loc_enc, df_processed = preprocess(df)
    model, r2, mae = train_model(X, y)
    save_artifacts(model, city_enc, loc_enc, df_processed, r2, mae)
    print("\n🎉 Training complete! Run `python app.py` to start the server.")