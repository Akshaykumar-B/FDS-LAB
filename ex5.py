import numpy as np

# Example fuel efficiency data (miles per gallon for different car models)
fuel_efficiency = np.array([18, 22, 25, 30, 35])

# Calculate the average fuel efficiency
average_efficiency = np.mean(fuel_efficiency)

# Determine percentage improvement between two specific car models
# Example: Compare model at index 0 (first model) and index 4 (last model)
percentage_improvement = ((fuel_efficiency[4] - fuel_efficiency[0]) / fuel_efficiency[0]) * 100

print("Average fuel efficiency:", average_efficiency)
print("Percentage improvement between model 1 and model 5:", percentage_improvement, "%")
