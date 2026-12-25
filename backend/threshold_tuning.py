
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("dataset/cleaned_credit_data.csv")

# Separate features and target
X = df.drop("default.payment.next.month", axis=1)
y = df["default.payment.next.month"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load SMOTENC model
model = joblib.load("smote_model.pkl")

# Get prediction probabilities
y_prob = model.predict_proba(X_test)[:, 1]

# Test different thresholds
thresholds = [0.5, 0.4, 0.3, 0.25]

for threshold in thresholds:

    y_pred = (y_prob >= threshold).astype(int)

    print("\n---------------------------")
    print("THRESHOLD:", threshold)
    print("---------------------------")

    print("Accuracy:",
          accuracy_score(y_test, y_pred))

    print("Precision:",
          precision_score(y_test, y_pred))

    print("Recall:",
          recall_score(y_test, y_pred))

    print("F1 Score:",
          f1_score(y_test, y_pred))

    print("ROC AUC:",
          roc_auc_score(y_test, y_prob))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
