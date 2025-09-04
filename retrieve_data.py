import requests
import pandas as pd
from datetime import datetime, timedelta,date
from curriencies import curriencies

# Define base URL
BASE_URL = "https://api.frankfurter.dev/v1"


# Define date range (past 1 year)
end_date = date(2025, 1, 1)
start_date = date(2024,1,1)

# Example: assume you have a function currencies() that returns a list of codes
codes = curriencies()   # e.g. ["USD", "EUR", "GBP"]

url = f"{BASE_URL}/{start_date}..{end_date}?from=INR&to={','.join(codes)}"

response = requests.get(url)
data = response.json()

# Convert to DataFrame
df = pd.DataFrame(data["rates"]).T

df.index = pd.to_datetime(df.index)
df.sort_index(inplace=True)

df.to_csv("rates.csv")

