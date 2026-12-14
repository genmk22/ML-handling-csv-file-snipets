"""
09. The nrows parameter
Read at most the first 100 data rows.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv", nrows=100)
print(df)
print("Rows loaded:", len(df))
