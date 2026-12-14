"""12. Specify column types while importing, e.g. preserve IDs as strings."""
import pandas as pd

df = pd.read_csv("data.csv", dtype={"customer_id": "string", "age": "Int64"})
print(df.dtypes)
