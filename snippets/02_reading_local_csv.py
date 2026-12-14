"""02. Load a local CSV file into a DataFrame."""
import pandas as pd

df = pd.read_csv("aug_train.csv")
print(df.head())
