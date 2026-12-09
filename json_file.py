import json
import pandas as pd

weather = json.load(open('weather.json'))
print(pd.json_normalize(weather))