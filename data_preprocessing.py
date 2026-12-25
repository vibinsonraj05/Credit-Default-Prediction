
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset/UCI_Credit_Card.csv")

# 1. Remove unnecessary ID column
df = df.drop("ID", axis=1)

# 2. Check missing values
print("Missing values before cleaning:")
print(df.isnull().sum().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Check dataset information
print("\nDataset Information:")
print(df.info())

# 5. Separate input features and target
X = df.drop("default.payment.next.month", axis=1)
y = df["default.payment.next.month"]

# 6. Display results
print("\nInput Features Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nTarget Distribution:")
print(y.value_counts())

# 7. Save cleaned dataset
cleaned_df = pd.concat([X, y], axis=1)

cleaned_df.to_csv(
    "dataset/cleaned_credit_data.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
