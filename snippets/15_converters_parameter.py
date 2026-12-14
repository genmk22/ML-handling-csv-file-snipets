"""
15. The converters parameter
Apply a conversion function to values while reading a particular column.
"""
import pandas as pd

def clean_team(value):
    return value.strip().upper()

df = pd.read_csv("teams.csv", converters={"team": clean_team})
print(df.head())
