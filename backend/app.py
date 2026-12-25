from pathlib import Path
import hmac
import os

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib


APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent
MODEL_PATH = Path(os.environ.get("CREDIT_MODEL_PATH", PROJECT_DIR / "smote_model.pkl"))
CREDENTIALS_PATH = Path(os.environ.get(
    "CREDIT_CREDENTIALS_CSV",
    APP_DIR / "local_data" / "dummy_user_credentials.csv",
))
CUSTOMERS_PATH = Path(os.environ.get(
    "CREDIT_CUSTOMERS_CSV",
    PROJECT_DIR / "dataset" / "UCI_Credit_Card.csv",
))

THRESHOLD = 0.40
FEATURES = [
    "LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE",
    "PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3",
    "BILL_AMT4", "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3",
    "PAY_AMT4", "PAY_AMT5", "PAY_AMT6",
]

app = Flask(__name__)
CORS(app)
model = joblib.load(MODEL_PATH)
credentials = pd.read_csv(
    CREDENTIALS_PATH,
    dtype={"username": "string", "dummy_password": "string"},
)
customers = pd.read_csv(CUSTOMERS_PATH).set_index("ID", drop=False)


def predict_features(features):
    customer = pd.DataFrame([[features[name] for name in FEATURES],], columns=FEATURES)
    probability = float(model.predict_proba(customer)[0][1])
    prediction = int(probability >= THRESHOLD)
    return {
        "default_probability": round(probability * 100, 2),
        "prediction": prediction,
        "risk_status": "Default Risk" if prediction else "No Default Risk",
        "threshold": THRESHOLD,
    }


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Credit Default Prediction API is running!"})


@app.route("/login", methods=["POST"])
def login():
    body = request.get_json(silent=True) or {}
    username = body.get("username", "")
    password = body.get("password", "")
    if not isinstance(username, str) or not isinstance(password, str) or not username or not password:
        return jsonify({"error": "Enter both username and password."}), 400

    matches = credentials.loc[credentials["username"] == username]
    authenticated = False
    customer_id = None
    if not matches.empty:
        account = matches.iloc[0]
        authenticated = hmac.compare_digest(str(account["dummy_password"]), password)
        if authenticated:
            customer_id = int(account["ID"])
    if not authenticated:
        return jsonify({"error": "Username or password is incorrect."}), 401

    customer = customers.loc[customer_id]
    features = {name: customer[name].item() if hasattr(customer[name], "item") else customer[name]
                for name in FEATURES}
    result = predict_features(features)
    return jsonify({"username": username, "customer_id": customer_id, **result})


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send customer features as a JSON object."}), 400
    missing = [feature for feature in FEATURES if feature not in data]
    if missing:
        return jsonify({"error": "Missing features", "fields": missing}), 400
    try:
        return jsonify(predict_features(data))
    except (TypeError, ValueError) as error:
        return jsonify({"error": str(error)}), 400
    except Exception:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "The model could not complete this prediction."}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
