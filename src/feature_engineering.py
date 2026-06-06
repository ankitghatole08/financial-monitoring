import pandas as pd
from src.database import engine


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