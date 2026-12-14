"""
17. Loading a large dataset in chunks
chunksize returns an iterator of smaller DataFrames rather than loading
the entire file into memory at once.
"""
import pandas as pd

total_rows = 0
for chunk in pd.read_csv("large_dataset.csv", chunksize=10_000):
    total_rows += len(chunk)
    # Process this batch here (filter, aggregate, clean, etc.).

print("Rows processed:", total_rows)
