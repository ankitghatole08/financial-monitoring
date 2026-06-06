import pandas as pd
from src.logger import logger
from sklearn.ensemble import IsolationForest

from src.database import engine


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

logger.info(
    "Starting Isolation Forest training"
)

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


logger.info(
    f"Generated {len(features)} ML alerts"
)