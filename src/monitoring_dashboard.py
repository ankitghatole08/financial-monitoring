import streamlit as st
import pandas as pd
import plotly.express as px

alerts = pd.read_csv(
    "data/ml_alerts.csv"
)

cases = pd.read_sql(
    "SELECT * FROM investigation_cases",
    "postgresql://postgres:admin@localhost:5432/aml_monitoring"
)

st.title(
    "Financial Crime Monitoring"
)

st.metric(
    "Customers",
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

st.metric(
    "Investigation Cases",
    len(cases)
)

fig = px.scatter(
    alerts,
    x="total_transactions",
    y="total_volume",
    color="is_anomaly"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader(
    "Open Cases"
)

st.dataframe(
    cases.head(100)
)