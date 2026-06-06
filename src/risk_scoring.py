import pandas as pd

alerts = pd.read_csv(
    "data/ml_alerts.csv"
)

high_risk = alerts[
    alerts["risk_score"] >= 70
]

print(
    f"High Risk Customers: {len(high_risk)}"
)

print(
    high_risk[
        [
            "customer_id",
            "risk_score",
            "is_anomaly"
        ]
    ].head(20)
)