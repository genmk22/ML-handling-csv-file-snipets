"""
05. The index_col parameter
Choose a CSV column to use as the DataFrame row index.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv", index_col="enrollee_id")
print(df.head())
