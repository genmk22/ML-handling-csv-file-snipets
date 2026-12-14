"""08. Modern alternative to legacy read_csv(squeeze=True): select the column."""
import pandas as pd

gender = pd.read_csv("aug_train.csv", usecols=["gender"])["gender"]
print(gender)
print(type(gender))
