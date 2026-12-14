"""
06. The header parameter
header=1 uses the second row as column labels (zero-based index).
"""
import pandas as pd

df = pd.read_csv("test.csv", header=1)
print(df.head())
