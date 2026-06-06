import pandas as pd
from sqlalchemy import create_engine

DB_USER = "postgres"
DB_PASSWORD = "admin"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "aml_monitoring"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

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