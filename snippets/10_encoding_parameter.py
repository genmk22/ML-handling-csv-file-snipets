"""
10. The encoding parameter
Specify the text encoding used by the CSV file.
"""
import pandas as pd

df = pd.read_csv("zomato.csv", encoding="latin-1")
print(df.head())
