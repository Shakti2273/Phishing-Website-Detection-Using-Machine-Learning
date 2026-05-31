"""
app.py  –  PhishGuard Flask Backend
Run: python app.py
"""

import os
import pickle
import json
from flask import Flask, request, jsonify, render_template
from feature_extractor import extract_features, features_to_list

app = Flask(__name__)

MODEL_PATH = "model/phishing_model.pkl"
model = None


def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        print(f"[INFO] Model loaded from {MODEL_PATH}")
    else:
        print("[WARN] No trained model found. Run `python train_model.py` first.")


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    # Basic URL sanitisation
    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    features_dict = extract_features(url)
    features_list = features_to_list(features_dict)

    if model is None:
        return jsonify({"error": "Model not loaded. Run train_model.py first."}), 503

    prediction = model.predict([features_list])[0]
    proba = model.predict_proba([features_list])[0]

    confidence = round(float(max(proba)) * 100, 2)
    label = "phishing" if prediction == 1 else "legitimate"

    risk_score = round(float(proba[1]) * 100, 2)   # probability of phishing

    if risk_score >= 70:
        verdict = "Phishing"
        risk_level = "High"
    elif risk_score >= 40:
        verdict = "Suspicious"
        risk_level = "Medium"
    else:
        verdict = "Safe"
        risk_level = "Low"

    return jsonify({
        "url": url,
        "verdict": verdict,
        "label": label,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "confidence": confidence,
        "features": features_dict,
    })


@app.route("/features", methods=["POST"])
def get_features():
    """Return just the extracted features for a URL (debugging/inspection)."""
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()
    if not url:
        return jsonify({"error": "No URL provided"}), 400
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
    return jsonify(extract_features(url))


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": model is not None,
        "model_path": MODEL_PATH,
    })


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    load_model()
    app.run(debug=True, host="0.0.0.0", port=5000)