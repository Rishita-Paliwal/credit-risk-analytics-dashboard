from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import pandas as pd
import os

url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=os.getenv("DB_PASSWORD"),
    host="localhost",
    port=5432,
    database="credit_risk_db"
)

engine = create_engine(url)

df = pd.read_sql("SELECT * FROM customer_risk", engine)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nEmployment Status Values:")
print(df["employment_status"].value_counts())
# Standardize employment status values

df["employment_status"] = df["employment_status"].replace({
    "EMP": "Employed",
    "employed": "Employed"
})

print("\nEmployment Status After Cleaning:")

print(df["employment_status"].value_counts())

# Fill missing values using median

df["income"] = df["income"].fillna(df["income"].median())

df["credit_score"] = df["credit_score"].fillna(df["credit_score"].median())

df["loan_balance"] = df["loan_balance"].fillna(df["loan_balance"].median())

print("\nMissing Values After Cleaning:")

print(df.isnull().sum())

#risk segmentation
def classify_risk(score):

    if score >= 700:
        return "Low Risk"

    elif score >= 600:
        return "Medium Risk"

    else:
        return "High Risk"


df["risk_segment"] = df["credit_score"].apply(classify_risk)

print("\nRisk Segmentation:")

print(df["risk_segment"].value_counts())