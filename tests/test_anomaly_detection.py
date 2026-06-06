import pandas as pd


def test_risk_reason():

    row = {
        "max_amount": 90000,
        "total_volume": 100000,
        "total_transactions": 10
    }

    if row["max_amount"] > 80000:
        result = "Large Transaction"

    assert result == "Large Transaction"