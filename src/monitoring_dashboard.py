import streamlit as st
import pandas as pd
import plotly.express as px

alerts = pd.read_csv(
    "data/prioritized_alerts.csv"
)

st.title(
    "AML Monitoring Platform"
)

st.metric(
    "Total Customers",
    len(alerts)
)

st.metric(
    "High Priority Alerts",
    len(
        alerts[
            alerts["priority"]
            == "HIGH"
        ]
    )
)

priority_chart = px.histogram(
    alerts,
    x="priority"
)

st.plotly_chart(
    priority_chart,
    use_container_width=True
)

scatter = px.scatter(
    alerts,
    x="centrality_score",
    y="network_risk",
    color="priority"
)

st.plotly_chart(
    scatter,
    use_container_width=True
)

st.dataframe(
    alerts.sort_values(
        "network_risk",
        ascending=False
    ).head(100)
)