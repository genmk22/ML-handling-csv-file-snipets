"""
16. The na_values parameter
Treat specified strings as missing values (NaN).
The dict form limits the missing-value marker to a particular column.
"""
import pandas as pd

df = pd.read_csv("employees.csv", na_values={"gender": ["unknown", "n/a"]})
print(df.isna().sum())
