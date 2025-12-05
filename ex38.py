import pandas as pd
import numpy as np

df = pd.read_csv("city_temperature.csv")

print("First 5 rows of dataset:")
print(df.head())

city_means = df.groupby("city")["temperature"].mean()
city_std = df.groupby("city")["temperature"].std()
city_max = df.groupby("city")["temperature"].max()
city_min = df.groupby("city")["temperature"].min()

city_range = city_max - city_min

print("\n----- Mean Temperature of Each City -----")
print(city_means)

print("\n----- Standard Deviation of Each City -----")
print(city_std)

highest_range_city = city_range.idxmax()
most_consistent_city = city_std.idxmin()

print("\n----- Results Summary -----")
print(f"City with highest temperature range: {highest_range_city} (Range: {city_range[highest_range_city]:.2f})")
print(f"Most consistent city (lowest standard deviation): {most_consistent_city} (Std Dev: {city_std[most_consistent_city]:.2f})")
