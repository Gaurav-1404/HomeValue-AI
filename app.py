"""
app.py - Flask Backend for House Price Prediction System
Routes:
  GET  /           → Homepage
  GET  /predict    → Prediction form page
  POST /predict_price → Returns predicted price (JSON)
  GET  /api/localities → Returns localities for a given city (JSON)
  GET  /about      → About page
"""

from flask import Flask, render_template, request, jsonify
import pickle
import json
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# ─────────────────────────────────────────────
# Load model artifacts at startup
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_artifact(filename):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "rb") as f:
        return pickle.load(f)

def load_json(filename):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "r") as f:
        return json.load(f)

try:
    model           = load_artifact("model.pkl")
    city_encoder    = load_artifact("city_encoder.pkl")
    locality_encoder= load_artifact("locality_encoder.pkl")
    city_locality   = load_json("city_locality_map.json")
    metrics         = load_json("model_metrics.json")
    cities          = sorted(city_locality.keys())
    print("✅ All model artifacts loaded successfully.")
except FileNotFoundError as e:
    print(f"❌ ERROR: {e}")
    print("   Run `python model.py` first to train and save the model.")
    model = city_encoder = locality_encoder = city_locality = metrics = None
    cities = []

# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────

@app.route("/")
def home():
    """Render the homepage."""
    return render_template("index.html", metrics=metrics)


@app.route("/predict")
def predict_page():
    """Render the prediction form page."""
    return render_template(
        "predict.html",
        cities=cities,
        metrics=metrics
    )


@app.route("/about")
def about():
    """Render the about page."""
    return render_template("about.html", metrics=metrics)


@app.route("/api/localities")
def get_localities():
    """
    API: Return locality list for a given city.
    Query param: ?city=Mumbai
    """
    city = request.args.get("city", "")
    localities = city_locality.get(city, [])
    return jsonify({"localities": localities})


@app.route("/predict_price", methods=["POST"])
def predict_price():
    """
    API: Accept form data, run model inference, return predicted price.
    Expected JSON body:
      { city, locality, area, bhk, bathroom }
    """
    if model is None:
        return jsonify({"error": "Model not loaded. Please train the model first."}), 500

    try:
        data = request.get_json()

        city      = data.get("city", "").strip()
        locality  = data.get("locality", "").strip()
        area      = float(data.get("area", 0))
        bhk       = int(data.get("bhk", 0))
        bathroom  = int(data.get("bathroom", 0))

        # ── Validation ──
        if not city or not locality:
            return jsonify({"error": "City and locality are required."}), 400
        if area <= 0:
            return jsonify({"error": "Area must be a positive number."}), 400
        if bhk <= 0 or bhk > 10:
            return jsonify({"error": "BHK must be between 1 and 10."}), 400
        if bathroom <= 0 or bathroom > 10:
            return jsonify({"error": "Bathrooms must be between 1 and 10."}), 400

        # ── Encode categorical features ──
        known_cities = list(city_encoder.classes_)
        known_localities = list(locality_encoder.classes_)

        if city not in known_cities:
            return jsonify({"error": f"Unknown city: {city}"}), 400
        if locality not in known_localities:
            return jsonify({"error": f"Unknown locality: {locality}"}), 400

        city_enc     = city_encoder.transform([city])[0]
        locality_enc = locality_encoder.transform([locality])[0]

        # ── Predict ──
        features = np.array([[city_enc, locality_enc, area, bhk, bathroom]])
        predicted_price = model.predict(features)[0]

        # Format price in Indian numbering system
        price_formatted = format_indian_number(int(predicted_price))
        price_in_lakhs  = round(predicted_price / 100000, 2)
        price_in_crores = round(predicted_price / 10000000, 2)

        return jsonify({
            "price": int(predicted_price),
            "price_formatted": price_formatted,
            "price_lakhs": price_in_lakhs,
            "price_crores": price_in_crores,
            "city": city,
            "locality": locality,
            "area": area,
            "bhk": bhk,
            "bathroom": bathroom
        })

    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


# ─────────────────────────────────────────────
# Helper: Indian number formatting
# ─────────────────────────────────────────────
def format_indian_number(n):
    """Convert 18500000 → '1,85,00,000'"""
    s = str(n)
    if len(s) <= 3:
        return s
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.append(rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.append(rest)
    return ",".join(reversed(parts)) + "," + last3


# ─────────────────────────────────────────────
# Run
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)