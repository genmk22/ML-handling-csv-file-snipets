"""
08. squeeze (legacy syntax)
Modern Pandas no longer accepts squeeze=True in read_csv.
Select the column after loading to obtain a Series instead.
"""
import pandas as pd

gender = pd.read_csv("aug_train.csv", usecols=["gender"])["gender"]
print(gender)
print(type(gender))
