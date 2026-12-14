"""
07. The usecols parameter
Load only columns needed for the analysis.
"""
import pandas as pd

df = pd.read_csv("aug_train.csv", usecols=["enrollee_id", "gender", "education_level"])
print(df.head())
