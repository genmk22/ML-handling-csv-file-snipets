"""
11. Skipping malformed lines
Modern equivalent of the older error_bad_lines=False option.
Skipped rows are lost, so inspect warnings and validate the source file.
"""
import pandas as pd

df = pd.read_csv(
    "BX-Books.csv",
    sep=";",
    encoding="latin-1",
    on_bad_lines="skip"
)
print(df.head())
