"""03. Download CSV text from a URL and parse it with Pandas."""
import requests
import pandas as pd
from io import StringIO

url = "https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv"
response = requests.get(url, timeout=30)
response.raise_for_status()
df = pd.read_csv(StringIO(response.text))
print(df.head())
