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

print(df.head())
print("\nTotal Records:", len(df))