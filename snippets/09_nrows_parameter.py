"""
09. The nrows parameter
Read only the first 100 rows for a quick preview.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv", nrows=100)
print(df)
print("Rows loaded:", len(df))
