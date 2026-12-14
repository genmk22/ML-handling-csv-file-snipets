"""
13. Parsing dates
Use parse_dates to load date-like text as datetime values.
"""
import pandas as pd

df = pd.read_csv("matches.csv", parse_dates=["date"])
print(df.dtypes)
