from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker()

NUM_CUSTOMERS = 10000
NUM_TRANSACTIONS = 100000


def generate_customers():
    customers = []

    for customer_id in range(1, NUM_CUSTOMERS + 1):
        customers.append(
            {
                "customer_id": customer_id,
                "full_name": fake.name(),
                "country": fake.country(),
                "occupation": fake.job(),
                "risk_level": random.choice(
                    ["LOW", "MEDIUM", "HIGH"]
                ),
                "account_open_date": fake.date_between(
                    start_date="-10y",
                    end_date="today",
                ),
            }
        )

    return pd.DataFrame(customers)


def generate_transactions():
    transactions = []

    for transaction_id in range(
        1,
        NUM_TRANSACTIONS + 1,
    ):
        sender = random.randint(
            1,
            NUM_CUSTOMERS,
        )

        receiver = random.randint(
            1,
            NUM_CUSTOMERS,
        )

        transaction_time = (
            datetime.now()
            - timedelta(
                days=random.randint(
                    0,
                    365,
                )
            )
        )

        transactions.append(
            {
                "transaction_id": transaction_id,
                "sender_id": sender,
                "receiver_id": receiver,
                "amount": round(
                    random.uniform(
                        10,
                        50000,
                    ),
                    2,
                ),
                "currency": "EUR",
                "timestamp": transaction_time,
            }
        )

    return pd.DataFrame(transactions)


if __name__ == "__main__":
    customers = generate_customers()
    transactions = generate_transactions()

    customers.to_csv(
        "data/customers.csv",
        index=False,
    )

    transactions.to_csv(
        "data/transactions.csv",
        index=False,
    )

    print("Data generated successfully.")