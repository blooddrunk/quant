import pandas as pd

# Create a sample Series
s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

rolling = s.rolling(window=3)
# Calculate a rolling mean with a window of 3
rolling_mean = rolling.mean()
print("rolling_mean\n", rolling_mean)
print("rolling.sum()\n", rolling.sum())
print("rolling.count()\n", rolling.count())
print("rolling.median()\n", rolling.median())
print("rolling.quantile(0.25)\n", rolling.quantile(0.25))
print("rolling.quantile(0.75)\n", rolling.quantile(0.75))


# Convert a single string
date_string = "2023-10-26 14:30:00"
datetime_obj = pd.to_datetime(date_string)
print(f"Single datetime object: {datetime_obj}")

# Convert a Series of strings
date_series = pd.Series(["01/15/2024", "02/20/2024", "03/25/2024"])
datetime_series = pd.to_datetime(date_series, format="%m/%d/%Y")
print(f"\nSeries of datetime objects:\n{datetime_series}")
