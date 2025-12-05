import numpy as np

# Sample 3x3 matrix (each row = different product prices in past month)
sales_data = np.array([
    [1200, 1300, 1100],
    [1500, 1600, 1550],
    [900,  950,  1000]
])

# Calculate average price of all products sold
average_price = np.mean(sales_data)

print("Average price of all products sold:", average_price)
