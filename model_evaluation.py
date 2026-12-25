
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    roc_curve,
    auc,
    classification_report
)

# 1. Load cleaned dataset
df = pd.read_csv("dataset/cleaned_credit_data.csv")

# 2. Separate features and target
X = df.drop("default.payment.next.month", axis=1)
y = df["default.payment.next.month"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Load trained Random Forest model
model = joblib.load("backend_model.pkl")

# 5. Make predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# 6. Print classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# --------------------------------
# GRAPH 1: CONFUSION MATRIX
# --------------------------------

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["No Default", "Default"],
    yticklabels=["No Default", "Default"]
)

plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()
plt.savefig("dataset/confusion_matrix.png")
plt.show()

# --------------------------------
# GRAPH 2: FEATURE IMPORTANCE
# --------------------------------

importance = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=False).head(10)

plt.figure(figsize=(9, 6))

importance.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Important Features")
plt.xlabel("Importance Score")
plt.ylabel("Features")

plt.tight_layout()
plt.savefig("dataset/feature_importance.png")
plt.show()

# --------------------------------
# GRAPH 3: ROC CURVE
# --------------------------------

fpr, tpr, thresholds = roc_curve(
    y_test,
    y_prob
)

roc_auc = auc(fpr, tpr)

plt.figure(figsize=(7, 5))

plt.plot(
    fpr,
    tpr,
    label=f"Random Forest (AUC = {roc_auc:.3f})"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--"
)

plt.title("ROC Curve")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.legend()
plt.tight_layout()

plt.savefig("dataset/roc_curve.png")
plt.show()

# 7. Print ROC AUC score
print("\nROC AUC Score:", round(roc_auc, 4))

print("\nModel evaluation completed successfully!")
