"""16. Treat selected text markers as missing; dict form is column-specific."""
import pandas as pd

df = pd.read_csv("employees.csv", na_values={"gender": ["unknown", "n/a"]})
print(df.isna().sum())
