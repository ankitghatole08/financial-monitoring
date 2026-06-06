import pandas as pd

alerts = pd.read_csv(
    "data/prioritized_alerts.csv"
)

report = f"""
AML EXECUTIVE REPORT

Total Customers:
{len(alerts)}

High Priority Alerts:
{len(alerts[alerts['priority']=='HIGH'])}

Medium Priority Alerts:
{len(alerts[alerts['priority']=='MEDIUM'])}

Low Priority Alerts:
{len(alerts[alerts['priority']=='LOW'])}
"""

with open(
    "docs/executive_report.txt",
    "w"
) as f:

    f.write(report)

print(report)