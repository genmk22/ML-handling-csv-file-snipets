"""
06. The header parameter
header=1 uses the second row (zero-based position 1) as column labels.
"""
import pandas as pd

df = pd.read_csv("test.csv", header=1)
print(df.head())
