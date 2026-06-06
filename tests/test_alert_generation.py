import pandas as pd

from src.rule_engine import (
    generate_structuring_alerts,
)


def test_structuring_rule():

    df = pd.DataFrame(
        {
            "sender_id": [
                1,
                1,
                1,
                1,
                1,
                2,
            ],
            "amount": [
                9500,
                9600,
                9700,
                9800,
                9900,
                100,
            ],
        }
    )

    alerts = (
        generate_structuring_alerts(
            df,
            9000,
            9999.99,
            5,
        )
    )

    assert len(alerts) == 1