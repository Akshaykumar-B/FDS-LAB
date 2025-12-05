import numpy as np
import pandas as pd
from scipy import stats

# Load dataset
data = pd.read_csv("rare_elements.csv")
concentrations = data.values.flatten()  # convert to 1D NumPy array

# User inputs
sample_size = int(input("Enter sample size: "))
confidence_level = float(input("Enter confidence level (e.g., 0.95 for 95%): "))
precision_level = float(input("Enter desired level of precision: "))

# Take random sample
sample = np.random.choice(concentrations, sample_size, replace=False)

# Point estimate (sample mean)
sample_mean = np.mean(sample)

# Standard error
standard_error = np.std(sample, ddof=1) / np.sqrt(sample_size)

# t critical value
t_value = stats.t.ppf((1 + confidence_level) / 2, df=sample_size - 1)

# Confidence interval
margin_of_error = t_value * standard_error
lower_bound = sample_mean - margin_of_error
upper_bound = sample_mean + margin_of_error

# Display results
print("\n----- Estimation Results -----")
print(f"Sample Mean (Point Estimate): {sample_mean:.4f}")
print(f"Confidence Interval: ({lower_bound:.4f}, {upper_bound:.4f})")
print(f"Margin of Error: ±{margin_of_error:.4f}")
print(f"Desired Precision Level Entered: {precision_level}")
