"""
10. The encoding parameter
Specify the character encoding used by the input file.
"""
import pandas as pd

df = pd.read_csv("zomato.csv", encoding="latin-1")
print(df.head())
