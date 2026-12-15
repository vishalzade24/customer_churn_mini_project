"""Customer Churn Analysis - beginner-friendly Python script."""
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent

# 1. Load data
df = pd.read_csv(PROJECT_DIR / "customers.csv")
print("\n--- First five rows ---")
print(df.head())

# 2. Understand the data
print("\n--- Shape ---", df.shape)
print("\n--- Data types and non-null counts ---")
df.info()
print("\n--- Missing values ---\n", df.isnull().sum())
print("\n--- Duplicate rows ---", df.duplicated().sum())

# 3. Clean data
df = df.drop_duplicates()
df["gender"] = df["gender"].str.strip().str.title()
df["contract"] = df["contract"].str.strip().str.title()
df["churn"] = df["churn"].str.strip().str.title()
df["tenure_months"] = pd.to_numeric(df["tenure_months"], errors="coerce")
df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
df = df.dropna(subset=["customer_id", "tenure_months", "contract",
                       "monthly_charges", "churn"])

# 4. KPI calculations
total = len(df)
churned = (df["churn"] == "Yes").sum()
churn_rate = churned / total * 100 if total else 0
print(f"\nTotal customers: {total}")
print(f"Churned customers: {churned}")
print(f"Churn rate: {churn_rate:.1f}%")
print(f"Average monthly charge: {df['monthly_charges'].mean():.2f}")

# 5. Analysis
print("\n--- Customers and churn by contract ---")
print(df.groupby("contract").agg(
    customers=("customer_id", "count"),
    churned=("churn", lambda x: (x == "Yes").sum())
))
print("\n--- Average monthly charges by churn ---")
print(df.groupby("churn")["monthly_charges"].mean().round(2))

# 6. Visualizations
df["churn"].value_counts().reindex(["No", "Yes"]).plot(
    kind="bar", title="Customer Count by Churn", xlabel="Churn", ylabel="Customers"
)
plt.tight_layout()
plt.savefig(PROJECT_DIR / "churn_count.png")
plt.show()

contract_churn = pd.crosstab(df["contract"], df["churn"])
contract_churn.plot(kind="bar", title="Churn by Contract", xlabel="Contract", ylabel="Customers")
plt.tight_layout()
plt.savefig(PROJECT_DIR / "churn_by_contract.png")
plt.show()

# 7. Export cleaned data
df.to_csv(PROJECT_DIR / "customers_cleaned.csv", index=False)
print("\nSaved customers_cleaned.csv and chart images.")
