"""
12. The dtype parameter
Set column data types while loading a CSV. This helps preserve IDs
and identifiers that should be treated as text.
"""
import pandas as pd

df = pd.read_csv("data.csv", dtype={"customer_id": "string", "age": "Int64"})
print(df.dtypes)
