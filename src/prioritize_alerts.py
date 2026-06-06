import pandas as pd

alerts = pd.read_csv(
    "data/enhanced_risk_scores.csv"
)

alerts["priority"] = "LOW"

alerts.loc[
    alerts["network_risk"] >= 80,
    "priority"
] = "HIGH"

alerts.loc[
    (
        alerts["network_risk"] >= 50
    )
    &
    (
        alerts["network_risk"] < 80
    ),
    "priority"
] = "MEDIUM"

alerts.to_csv(
    "data/prioritized_alerts.csv",
    index=False
)

print(
    alerts[
        [
            "customer_id",
            "network_risk",
            "priority"
        ]
    ]
    .sort_values(
        "network_risk",
        ascending=False
    )
    .head(20)
)