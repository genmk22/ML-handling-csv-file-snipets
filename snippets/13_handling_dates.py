"""13. Parse a date-like column as datetime when loading the CSV."""
import pandas as pd

df = pd.read_csv("matches.csv", parse_dates=["date"])
print(df.dtypes)
