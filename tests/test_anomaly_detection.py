import pandas as pd

from sklearn.ensemble import IsolationForest


def test_isolation_forest():

    data = pd.DataFrame(
        {
            "x": [
                1,
                2,
                3,
                100
            ]
        }
    )

    model = IsolationForest(
        contamination=0.25,
        random_state=42
    )

    result = model.fit_predict(data)

    assert -1 in result