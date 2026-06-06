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


def build_customer_features():

    query = """
    SELECT *
    FROM transactions
    """

    transactions = pd.read_sql(
        query,
        engine
    )

    features = (
        transactions
        .groupby("sender_id")
        .agg(
            total_transactions=("transaction_id", "count"),
            total_volume=("amount", "sum"),
            avg_amount=("amount", "mean"),
            max_amount=("amount", "max")
        )
        .reset_index()
    )

    features.rename(
        columns={
            "sender_id": "customer_id"
        },
        inplace=True
    )

    return features


if __name__ == "__main__":

    features = build_customer_features()

    features.to_csv(
        "data/customer_features.csv",
        index=False
    )

    print(features.head())