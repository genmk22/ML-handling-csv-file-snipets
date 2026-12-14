"""
03. Opening a CSV file from a URL
Fetch CSV text, wrap it as a file-like object, and parse it.
"""
import requests
import pandas as pd
from io import StringIO

url = "https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv"
response = requests.get(url, timeout=30)
response.raise_for_status()
df = pd.read_csv(StringIO(response.text))
print(df.head())
