"""
14. Custom function with rename
Use a function to transform values in a selected column.
"""
import pandas as pd

df = pd.read_csv("IPL Matches 2008-2020.csv")

def shorten_team(team):
    if team == "Royal Challengers Bangalore":
        return "RCB"
    return team

df["team1"] = df["team1"].apply(shorten_team)
print(df["team1"].head())
