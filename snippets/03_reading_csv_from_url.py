"""
03. Opening a CSV file from a URL
Download CSV text using requests, wrap it in StringIO, then parse it.
"""
import requests
import pandas as pd
from io import StringIO

url = "https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv"
response = requests.get(url, timeout=30)
response.raise_for_status()
csv_data = StringIO(response.text)
df = pd.read_csv(csv_data)
print(df.head())
