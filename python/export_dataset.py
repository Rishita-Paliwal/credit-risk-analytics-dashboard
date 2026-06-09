from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import pandas as pd
import os

# Database Connection

url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=os.getenv("DB_PASSWORD"),
    host="localhost",
    port=5432,
    database="credit_risk_db"
)

engine = create_engine(url)

# Load Data

df = pd.read_sql("SELECT * FROM customer_risk", engine)

# ----------------------------
# Data Cleaning
# ----------------------------

df["employment_status"] = df["employment_status"].replace({
    "EMP": "Employed",
    "employed": "Employed"
})

df["income"] = df["income"].fillna(df["income"].median())
df["credit_score"] = df["credit_score"].fillna(df["credit_score"].median())
df["loan_balance"] = df["loan_balance"].fillna(df["loan_balance"].median())

# ----------------------------
# Risk Segmentation
# ----------------------------

def classify_risk(score):

    if score >= 700:
        return "Low Risk"

    elif score >= 600:
        return "Medium Risk"

    else:
        return "High Risk"

df["risk_segment"] = df["credit_score"].apply(classify_risk)

# ----------------------------
# Export Dataset
# ----------------------------

output_file = "processed_credit_risk.csv"

df.to_csv(output_file, index=False)

print(f"\nDataset exported successfully: {output_file}")

print(f"Total Records: {len(df)}")