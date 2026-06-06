import streamlit as st
import pandas as pd
import plotly.express as px

alerts = pd.read_csv(
    "data/ml_alerts.csv"
)

st.title(
    "AML Monitoring Dashboard"
)

st.metric(
    "Total Customers",
    len(alerts)
)

st.metric(
    "Anomalies",
    len(
        alerts[
            alerts["is_anomaly"] == 1
        ]
    )
)

fig = px.histogram(
    alerts,
    x="risk_score"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    alerts.sort_values(
        "risk_score",
        ascending=False
    ).head(50)
)