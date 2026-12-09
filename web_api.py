import pandas as pd
import requests
url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 27.7, "longitude": 85.3, "forecast_days": 3,
          "daily": "temperature_2m_max", "timezone": "Asia/Kathmandu"}

response = requests.get(url, params = params, timeout = 10)
print(response.status_code)
daily = pd.DataFrame(response.json()["daily"])
print(daily)