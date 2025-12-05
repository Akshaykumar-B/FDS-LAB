import numpy as np

# Example structure: [bedrooms, square_feet, price]
house_data = np.array([
    [3, 1800, 250000],
    [5, 3000, 450000],
    [4, 2200, 350000],
    [6, 3200, 500000],
    [5, 2800, 420000]
])

# Filter houses with more than 4 bedrooms
filtered_houses = house_data[house_data[:, 0] > 4]

# Compute average sale price for these houses
average_price = np.mean(filtered_houses[:, 2])

print("Average sale price of houses with more than four bedrooms:", average_price)
