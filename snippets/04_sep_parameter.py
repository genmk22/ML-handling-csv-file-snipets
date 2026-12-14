"""
04. The sep parameter
Use sep to specify the field delimiter. TSV files use a tab character.
"""
import pandas as pd

names = ["sno", "name", "release_year", "rating", "votes", "genres"]
df = pd.read_csv("movie_titles_metadata.tsv", sep="\t", names=names)
print(df.head())
