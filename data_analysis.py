
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset/UCI_Credit_Card.csv")

# 1. Display first 5 records
print("\n----- FIRST 5 RECORDS -----")
print(df.head())

# 2. Dataset information
print("\n----- DATASET INFORMATION -----")
print(df.info())

# 3. Statistical summary
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe())

# 4. Number of rows and columns
print("\n----- DATASET SHAPE -----")
print(df.shape)

# 5. Check missing values
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# 6. Check duplicate records
print("\n----- DUPLICATE RECORDS -----")
print(df.duplicated().sum())

# 7. Check target distribution
print("\n----- DEFAULT DISTRIBUTION -----")
print(df["default.payment.next.month"].value_counts())
