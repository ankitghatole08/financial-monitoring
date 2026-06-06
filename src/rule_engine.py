import yaml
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


def load_rules():
    with open("config/rules.yaml", "r") as file:
        return yaml.safe_load(file)


def get_transactions():
    query = """
    SELECT *
    FROM transactions
    """
    return pd.read_sql(query, engine)


def generate_high_value_alerts(
    transactions,
    threshold,
):
    alerts = transactions[
        transactions["amount"] >= threshold
    ].copy()

    alerts["rule_name"] = (
        "high_value_transaction"
    )

    alerts["alert_score"] = 80

    return alerts


def generate_structuring_alerts(
    transactions,
    lower_limit,
    upper_limit,
    min_transactions,
):
    grouped = (
        transactions[
            (
                transactions["amount"]
                >= lower_limit
            )
            &
            (
                transactions["amount"]
                <= upper_limit
            )
        ]
        .groupby("sender_id")
        .size()
        .reset_index(name="count")
    )

    suspicious = grouped[
        grouped["count"]
        >= min_transactions
    ]

    alerts = suspicious.copy()

    alerts["rule_name"] = "structuring"
    alerts["alert_score"] = 90

    return alerts


def save_alerts(alerts_df):

    required_columns = [
        "transaction_id",
        "sender_id",
        "receiver_id",
        "amount",
        "currency",
        "timestamp",
        "rule_name",
        "alert_score",
    ]

    for col in required_columns:
        if col not in alerts_df.columns:
            alerts_df[col] = None

    alerts_df = alerts_df[required_columns]

    if alerts_df.empty:
        print("No alerts generated.")
        return

    alerts_df.to_sql(
        "generated_alerts",
        engine,
        if_exists="append",
        index=False,
    )

    print(
        f"{len(alerts_df)} alerts inserted."
    )


def main():

    rules = load_rules()

    transactions = get_transactions()

    final_alerts = []

    for rule in rules["rules"]:

        if not rule["enabled"]:
            continue

        if (
            rule["rule_name"]
            == "high_value_transaction"
        ):

            alerts = (
                generate_high_value_alerts(
                    transactions,
                    rule["threshold"],
                )
            )

            final_alerts.append(alerts)

        elif (
            rule["rule_name"]
            == "structuring"
        ):

            alerts = (
                generate_structuring_alerts(
                    transactions,
                    rule["lower_limit"],
                    rule["upper_limit"],
                    rule["min_transactions"],
                )
            )

            final_alerts.append(alerts)

    if len(final_alerts) > 0:

        result = pd.concat(
            final_alerts,
            ignore_index=True,
        )

        save_alerts(result)

    print("Rule engine completed.")


if __name__ == "__main__":
    main()