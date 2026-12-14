"""11. Modern replacement for error_bad_lines=False; skipped rows are lost."""
import pandas as pd

df = pd.read_csv("BX-Books.csv", sep=";", encoding="latin-1", on_bad_lines="skip")
print(df.head())
