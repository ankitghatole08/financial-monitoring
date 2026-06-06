import pandas as pd

from src.rule_engine import (
    generate_high_value_alerts,
)


def test_high_value_rule():

    data = pd.DataFrame(
        {
            "amount": [
                5000,
                12000,
                25000,
            ]
        }
    )

    result = (
        generate_high_value_alerts(
            data,
            10000,
        )
    )

    assert len(result) == 2