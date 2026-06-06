from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker()

NUM_CUSTOMERS = 10000
NUM_TRANSACTIONS = 100000


def generate_customers():

    customers = []

    for customer_id in range(
        1,
        NUM_CUSTOMERS + 1
    ):

        customers.append(
            {
                "customer_id": customer_id,
                "full_name": fake.name(),
                "country": fake.country(),
                "occupation": fake.job(),
                "risk_level": random.choice(
                    [
                        "LOW",
                        "MEDIUM",
                        "HIGH"
                    ]
                ),
            }
        )

    return pd.DataFrame(customers)


def generate_transactions():

    transactions = []

    suspicious_accounts = random.sample(
        range(1, NUM_CUSTOMERS),
        100
    )

    for transaction_id in range(
        1,
        NUM_TRANSACTIONS + 1
    ):

        sender = random.randint(
            1,
            NUM_CUSTOMERS
        )

        receiver = random.randint(
            1,
            NUM_CUSTOMERS
        )

        amount = round(
            random.uniform(
                10,
                5000
            ),
            2
        )

        if sender in suspicious_accounts:

            amount = round(
                random.uniform(
                    20000,
                    100000
                ),
                2
            )

        transactions.append(
            {
                "transaction_id": transaction_id,
                "sender_id": sender,
                "receiver_id": receiver,
                "amount": amount,
                "currency": "EUR",
                "timestamp":
                datetime.now()
                -
                timedelta(
                    days=random.randint(
                        0,
                        365
                    )
                )
            }
        )

    return pd.DataFrame(
        transactions
    )


if __name__ == "__main__":

    customers = generate_customers()

    transactions = generate_transactions()

    customers.to_csv(
        "data/customers.csv",
        index=False
    )

    transactions.to_csv(
        "data/transactions.csv",
        index=False
    )

    print(
        "Data generated."
    )