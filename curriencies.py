import requests
import pandas as pd
def curriencies():
    # API URL
    url = 'https://api.frankfurter.dev/v1/currencies'

    # Get response
    response = requests.get(url)
    data = response.json()
    return data.keys()




