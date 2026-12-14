"""
07. The usecols parameter
Read only the selected columns from a CSV file.
"""
import pandas as pd

df = pd.read_csv(
    "aug_train.csv",
    usecols=["enrollee_id", "gender", "education_level"]
)
print(df.head())
