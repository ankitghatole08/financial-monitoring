import pandas as pd
from src.database import engine

alerts = pd.read_csv(
    "data/ml_alerts.csv"
)


def determine_reason(row):

    if row["max_amount"] > 80000:
        return "Large Transaction"

    if row["total_volume"] > 500000:
        return "High Transaction Volume"

    if row["total_transactions"] > 50:
        return "High Activity"

    return "ML Anomaly"


alerts["anomaly_reason"] = (
    alerts.apply(
        determine_reason,
        axis=1
    )
)

cases = alerts[
    alerts["is_anomaly"] == 1
].copy()

cases["case_status"] = "OPEN"

cases[
    [
        "customer_id",
        "risk_score",
        "anomaly_reason",
        "case_status"
    ]
].to_sql(
    "investigation_cases",
    engine,
    if_exists="replace",
    index=False
)

print(
    cases[
        [
            "customer_id",
            "risk_score",
            "anomaly_reason"
        ]
    ].head()
)