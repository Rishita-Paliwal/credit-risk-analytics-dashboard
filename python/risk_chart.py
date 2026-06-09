from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import pandas as pd
import matplotlib.pyplot as plt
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

# Handle Missing Values

df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)

# Risk Segmentation

def classify_risk(score):
    if score >= 700:
        return "Low Risk"
    elif score >= 600:
        return "Medium Risk"
    else:
        return "High Risk"

df["risk_segment"] = df["credit_score"].apply(classify_risk)

# Count Segments

risk_counts = df["risk_segment"].value_counts()

print(risk_counts)

# Create Chart

plt.figure(figsize=(8,5))

risk_counts.plot(kind="bar")

plt.title("Customer Risk Segmentation")

plt.xlabel("Risk Segment")

plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("risk_distribution.png")

plt.show()