from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from database.db import init_db, save_prediction, get_predictions

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "flood_model.joblib"
SCALER_PATH = BASE_DIR / "models" / "scaler.joblib"

app = Flask(__name__)
init_db()

FEATURES = ["rainfall_24h", "rainfall_72h", "river_discharge", "soil_wetness", "elevation", "temperature_c"]

def load_model():
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH) if SCALER_PATH.exists() else None
        return model, scaler
    return None, None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    rows = get_predictions(limit=20)
    return render_template("dashboard.html", rows=rows)

@app.route("/predict", methods=["GET", "POST"])
def predict_page():
    if request.method == "GET":
        return render_template("predict.html")
    try:
        data = {k: float(request.form[k]) for k in FEATURES}
        location = request.form.get("location", "Unknown").strip() or "Unknown"
        model, scaler = load_model()
        if model is None:
            return render_template("predict.html", error="Model not found. Run: python src/train.py first.")
        X = pd.DataFrame([[data[f] for f in FEATURES]], columns=FEATURES)
        if scaler is not None:
            X = scaler.transform(X)
        pred = int(model.predict(X)[0])
        labels = {0: "Low", 1: "Medium", 2: "High"}
        confidence = None
        if hasattr(model, "predict_proba"):
            confidence = round(float(np.max(model.predict_proba(X)[0])) * 100, 1)
        risk = labels.get(pred, "Unknown")
        save_prediction(location, data, risk, confidence)
        return render_template("predict.html", result={"location": location, "risk": risk, "confidence": confidence})
    except (ValueError, KeyError) as exc:
        return render_template("predict.html", error=f"Please enter valid numeric values. ({exc})")

@app.route("/api/predict", methods=["POST"])
def api_predict():
    payload = request.get_json(silent=True) or {}
    try:
        location = str(payload.get("location", "Unknown"))
        data = {k: float(payload[k]) for k in FEATURES}
        model, scaler = load_model()
        if model is None:
            return jsonify({"error": "Model not trained. Run python src/train.py"}), 503
        X = pd.DataFrame([[data[f] for f in FEATURES]], columns=FEATURES)
        if scaler is not None:
            X = scaler.transform(X)
        pred = int(model.predict(X)[0])
        labels = {0: "Low", 1: "Medium", 2: "High"}
        confidence = float(np.max(model.predict_proba(X)[0])) if hasattr(model, "predict_proba") else None
        risk = labels.get(pred, "Unknown")
        save_prediction(location, data, risk, confidence)
        return jsonify({"location": location, "risk_level": risk, "confidence": confidence,
                        "status": "research prototype; not an official warning"})
    except (KeyError, ValueError) as exc:
        return jsonify({"error": f"Invalid input: {exc}"}), 400

@app.route("/history")
def history():
    return render_template("history.html", rows=get_predictions(limit=100))

if __name__ == "__main__":
    app.run(debug=True)
