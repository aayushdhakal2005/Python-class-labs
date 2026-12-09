import pandas as pd

oct_df = pd.read_excel("hotel_bookings.xlsx", sheet_name="October")
print(oct_df)
sheets = pd.read_excel("hotel_bookings.xlsx", sheet_name=None)
print(list(sheets.keys()))