import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("stock_prices.csv")

print("First 5 rows of dataset:")
print(df.head())

closing_prices = df['close']

mean_price = closing_prices.mean()
std_dev = closing_prices.std()
variance = closing_prices.var()
price_range = closing_prices.max() - closing_prices.min()

print("\n----- Stock Price Variability Analysis -----")
print(f"Average Closing Price: {mean_price:.2f}")
print(f"Standard Deviation:    {std_dev:.2f}")
print(f"Variance:              {variance:.2f}")
print(f"Price Range:           {price_range:.2f}")

plt.plot(df['close'], marker='o')
plt.title("Daily Closing Price Trend")
plt.xlabel("Day Index")
plt.ylabel("Closing Price")
plt.grid(True)
plt.show()

plt.hist(closing_prices, bins=8)
plt.title("Stock Price Distribution")
plt.xlabel("Closing Price")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()
