"""Credit Default Prediction API, configured for local use and hosted WSGI servers."""
import math
import os
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.security import check_password_hash


APP_DIR = Path(__file__).resolve().parent
MODEL_PATH = Path(os.environ.get("CREDIT_MODEL_PATH", APP_DIR / "smote_model.pkl")).expanduser().resolve()
CREDENTIALS_PATH = Path(os.environ.get(
    "CREDIT_CREDENTIALS_CSV", APP_DIR / "local_data" / "dummy_user_credentials.csv",
)).expanduser().resolve()
CUSTOMERS_PATH = Path(os.environ.get(
    "CREDIT_CUSTOMERS_CSV", APP_DIR / "dataset" / "UCI_Credit_Card.csv",
)).expanduser().resolve()
THRESHOLD = 0.40
FEATURES = [
    "LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE",
    "PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3", "BILL_AMT4", "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3", "PAY_AMT4", "PAY_AMT5", "PAY_AMT6",
]

app = Flask(__name__)
allowed_origins = [origin.strip().rstrip("/") for origin in os.environ.get("CORS_ALLOWED_ORIGINS", "").split(",") if origin.strip()]
running_on_host = bool(os.environ.get("RENDER") or os.environ.get("RAILWAY_ENVIRONMENT"))
if not allowed_origins and not running_on_host and os.environ.get("FLASK_ENV") != "production":
    allowed_origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
CORS(app, resources={r"/*": {"origins": allowed_origins}})
_model = None


def get_model():
    global _model
    if _model is None:
        if not MODEL_PATH.is_file():
            raise FileNotFoundError(f"Model file was not found at {MODEL_PATH}. Set CREDIT_MODEL_PATH to the deployed SMOTENC model file.")
        _model = joblib.load(MODEL_PATH)
    return _model


def load_credentials():
    if not CREDENTIALS_PATH.is_file():
        raise FileNotFoundError(f"Credentials CSV was not found at {CREDENTIALS_PATH}. Set CREDIT_CREDENTIALS_CSV to a private CSV file.")
    frame = pd.read_csv(CREDENTIALS_PATH, dtype={"username": "string", "password_hash": "string"})
    required = {"ID", "username", "password_hash"}
    if not required.issubset(frame.columns):
        raise ValueError("Credentials CSV must contain ID, username, and password_hash columns.")
    return frame


def load_customers():
    if not CUSTOMERS_PATH.is_file():
        raise FileNotFoundError(f"Customer dataset was not found at {CUSTOMERS_PATH}. Set CREDIT_CUSTOMERS_CSV to its deployed path.")
    return pd.read_csv(CUSTOMERS_PATH).set_index("ID", drop=False)


def predict_features(features):
    try:
        row = [float(features[name]) for name in FEATURES]
        if not all(math.isfinite(value) for value in row):
            raise ValueError("All customer features must be finite numbers.")
    except (TypeError, ValueError) as error:
        raise ValueError("All 23 customer features must be valid numbers.") from error
    customer = pd.DataFrame([row], columns=FEATURES)
    probability = float(get_model().predict_proba(customer)[0][1])
    prediction = int(probability >= THRESHOLD)
    return {
        "default_probability": round(probability * 100, 2),
        "prediction": prediction,
        "risk_status": "Default Risk" if prediction else "No Default Risk",
        "threshold": THRESHOLD,
    }


@app.route("/", methods=["GET"])
@app.route("/health", methods=["GET"])
def health():
    problems = []
    for label, path in (("model", MODEL_PATH), ("credentials CSV", CREDENTIALS_PATH), ("customer dataset", CUSTOMERS_PATH)):
        if not path.is_file():
            problems.append(f"{label} missing: {path}")
    return jsonify({"status": "ok" if not problems else "degraded", "problems": problems}), (200 if not problems else 503)


@app.route("/login", methods=["POST"])
def login():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify({"error": "Send username and password as a JSON object."}), 400
    username, password = body.get("username"), body.get("password")
    if not isinstance(username, str) or not isinstance(password, str) or not username.strip() or not password:
        return jsonify({"error": "Enter both username and password."}), 400
    try:
        accounts = load_credentials()
        matches = accounts.loc[accounts["username"] == username.strip()]
        valid = False
        customer_id = None
        if not matches.empty:
            account = matches.iloc[0]
            stored_hash = account["password_hash"]
            if isinstance(stored_hash, str) and stored_hash:
                try:
                    valid = check_password_hash(stored_hash, password)
                except (ValueError, TypeError):
                    valid = False
            if valid:
                customer_id = int(account["ID"])
        if not valid:
            return jsonify({"error": "Username or password is incorrect."}), 401
        customers = load_customers()
        if customer_id not in customers.index:
            return jsonify({"error": "This account is not linked to a customer record."}), 404
        customer = customers.loc[customer_id]
        features = {name: customer[name] for name in FEATURES}
        result = predict_features(features)
        return jsonify({"username": username.strip(), "customer_id": customer_id, **result})
    except (FileNotFoundError, ValueError) as error:
        app.logger.error("Login service configuration error: %s", error)
        return jsonify({"error": str(error)}), 503
    except Exception:
        app.logger.exception("Login request failed")
        return jsonify({"error": "The login service could not complete this request."}), 500


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send customer features as a JSON object."}), 400
    missing = [feature for feature in FEATURES if feature not in data]
    if missing:
        return jsonify({"error": "Missing customer features.", "fields": missing}), 400
    try:
        return jsonify(predict_features(data))
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except FileNotFoundError as error:
        app.logger.error("Prediction service configuration error: %s", error)
        return jsonify({"error": str(error)}), 503
    except Exception:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "The model could not complete this prediction."}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
