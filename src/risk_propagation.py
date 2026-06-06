import pandas as pd

network = pd.read_csv(
    "data/network_scores.csv"
)

ml_alerts = pd.read_csv(
    "data/ml_alerts.csv"
)

merged = ml_alerts.merge(
    network,
    on="customer_id",
    how="left"
)

merged["network_risk"] = (
    merged["risk_score"]
    +
    (
        merged["centrality_score"]
        * 100
    )
)

merged.to_csv(
    "data/enhanced_risk_scores.csv",
    index=False
)

print(
    merged[
        [
            "customer_id",
            "risk_score",
            "network_risk"
        ]
    ].head()
)