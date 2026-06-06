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