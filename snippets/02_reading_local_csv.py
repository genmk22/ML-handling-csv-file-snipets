"""
02. Opening a local CSV file
Load a local CSV into a Pandas DataFrame.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv")
print(df.head())
