
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_credit_data.csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Default vs No Default
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="default.payment.next.month"
)

plt.title("Credit Default Distribution")
plt.xlabel("Default Status (0 = No, 1 = Yes)")
plt.ylabel("Number of Customers")

plt.savefig("dataset/default_distribution.png")
plt.show()


# 2. Age Distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="AGE",
    bins=30,
    kde=True
)

plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.savefig("dataset/age_distribution.png")
plt.show()


# 3. Credit Limit Distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="LIMIT_BAL",
    bins=30,
    kde=True
)

plt.title("Credit Limit Distribution")
plt.xlabel("Credit Limit")
plt.ylabel("Number of Customers")

plt.savefig("dataset/credit_limit.png")
plt.show()


# 4. Default by Education
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="EDUCATION",
    hue="default.payment.next.month"
)

plt.title("Default Status by Education")
plt.xlabel("Education Level")
plt.ylabel("Number of Customers")
plt.legend(title="Default Status")

plt.savefig("dataset/default_by_education.png")
plt.show()


# 5. Correlation Heatmap
plt.figure(figsize=(14, 10))

correlation = df.corr(numeric_only=True)

sns.heatmap(
    correlation,
    cmap="coolwarm",
    annot=False
)

plt.title("Feature Correlation Heatmap")

plt.savefig("dataset/correlation_heatmap.png")
plt.show()

print("EDA completed successfully!")
