import pandas as pd
from src.database import engine

customers = pd.read_csv("data/customers.csv")
transactions = pd.read_csv("data/transactions.csv")

customers.to_sql(
    "customers",
    engine,
    if_exists="replace",
    index=False,
)

transactions.to_sql(
    "transactions",
    engine,
    if_exists="replace",
    index=False,
)

print("Tables loaded successfully.")