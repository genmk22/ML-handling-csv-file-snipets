"""15. Apply a custom converter to values in a selected column."""
import pandas as pd

def clean_team(value):
    return value.strip().upper()

df = pd.read_csv("teams.csv", converters={"team": clean_team})
print(df.head())
