import pandas as pd

transactions = pd.read_csv(
    "data/transactions.csv"
)

nulls = transactions.isnull().sum()

duplicates = transactions.duplicated().sum()

print("NULLS")
print(nulls)

print()

print("DUPLICATES")
print(duplicates)

assert duplicates == 0

print(
    "Data Quality Check Passed"
)