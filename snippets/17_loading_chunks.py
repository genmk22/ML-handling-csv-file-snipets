"""17. Process a large CSV in smaller batches using chunksize."""
import pandas as pd

total_rows = 0
for chunk in pd.read_csv("large_dataset.csv", chunksize=10_000):
    total_rows += len(chunk)
    # Process this batch here.
print("Rows processed:", total_rows)
