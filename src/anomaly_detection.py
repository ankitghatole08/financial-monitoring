import pandas as pd

from sklearn.ensemble import IsolationForest

from sqlalchemy import create_engine

DB_USER = "postgres"
DB_PASSWORD = "admin"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "aml_monitoring"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


features = pd.read_csv(
    "data/customer_features.csv"
)

X = features[
    [
        "total_transactions",
        "total_volume",
        "avg_amount",
        "max_amount"
    ]
]

model = IsolationForest(
    contamination=0.02,
    random_state=42
)

model.fit(X)

features["is_anomaly"] = model.predict(X)

features["anomaly_score"] = model.decision_function(X)

features["is_anomaly"] = (
    features["is_anomaly"]
    .replace(
        {
            1: 0,
            -1: 1
        }
    )
)

features["risk_score"] = (
    (
        features["total_volume"]
        / features["total_volume"].max()
    )
    * 100
)

features.to_sql(
    "ml_alerts",
    engine,
    if_exists="replace",
    index=False
)

features.to_csv(
    "data/ml_alerts.csv",
    index=False
)

print(
    features[
        features["is_anomaly"] == 1
    ].head()
)