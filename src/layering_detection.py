import pandas as pd

transactions = pd.read_csv(
    "data/transactions.csv"
)

transactions["timestamp"] = pd.to_datetime(
    transactions["timestamp"]
)

transactions = transactions.sort_values(
    "timestamp"
)

layering_alerts = []

for sender in transactions[
    "sender_id"
].unique():

    customer_txns = transactions[
        transactions["sender_id"]
        == sender
    ]

    if len(customer_txns) < 3:
        continue

    amounts = customer_txns[
        "amount"
    ].head(3)

    if (
        amounts.max()
        - amounts.min()
    ) < 1000:

        layering_alerts.append(
            {
                "customer_id": sender,
                "reason": "Potential Layering"
            }
        )

alerts = pd.DataFrame(
    layering_alerts
)

alerts.to_csv(
    "data/layering_alerts.csv",
    index=False
)

print(alerts.head())