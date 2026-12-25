
import pandas as pd
import joblib

# Load trained SMOTENC model
model = joblib.load("smote_model.pkl")

# Selected threshold
THRESHOLD = 0.40

# Example customer information
customer = pd.DataFrame([{
    "LIMIT_BAL": 50000,
    "SEX": 2,
    "EDUCATION": 2,
    "MARRIAGE": 1,
    "AGE": 30,
    "PAY_0": 2,
    "PAY_2": 2,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 40000,
    "BILL_AMT2": 35000,
    "BILL_AMT3": 30000,
    "BILL_AMT4": 25000,
    "BILL_AMT5": 20000,
    "BILL_AMT6": 15000,
    "PAY_AMT1": 2000,
    "PAY_AMT2": 2000,
    "PAY_AMT3": 1500,
    "PAY_AMT4": 1500,
    "PAY_AMT5": 1000,
    "PAY_AMT6": 1000
}])

# Predict probability
probability = model.predict_proba(customer)[0][1]

# Apply threshold
prediction = 1 if probability >= THRESHOLD else 0

print("Default Probability:", round(probability * 100, 2), "%")

if prediction == 1:
    print("Prediction: Default Risk")
else:
    print("Prediction: No Default Risk")
