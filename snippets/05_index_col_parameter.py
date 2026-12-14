"""
05. The index_col parameter
Use an existing column as the row index.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv", index_col="enrollee_id")
print(df.head())
