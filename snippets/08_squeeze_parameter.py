"""
08. squeeze (legacy syntax)
Modern Pandas removed squeeze from read_csv. Select a single column instead.
"""
import pandas as pd

gender = pd.read_csv("aug_train.csv", usecols=["gender"])["gender"]
print(gender)
print(type(gender))
