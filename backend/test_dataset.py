import pandas as pd

df = pd.read_csv("dataset/UCI_Credit_Card.csv")

print(df.head())

print("Dataset Shape:", df.shape)

print("Columns:", df.columns.tolist())

print("Missing Values:")
print(df.isnull().sum())