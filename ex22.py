import pandas as pd
import numpy as np
from scipy import stats

# Load dataset
data = pd.read_csv("customer_reviews.csv")

# Extract ratings column (assuming column name is 'rating')
ratings = data['rating']

# Sample mean
mean_rating = ratings.mean()

# Sample size
n = len(ratings)

# Standard deviation
std_dev = ratings.std(ddof=1)

# Confidence level (example: 95%)
confidence_level = 0.95

# t-critical value
t_value = stats.t.ppf((1 + confidence_level) / 2, df=n - 1)

# Standard error
standard_error = std_dev / np.sqrt(n)

# Confidence interval
margin_of_error = t_value * standard_error
lower_ci = mean_rating - margin_of_error
upper_ci = mean_rating + margin_of_error

# Output results
print("----- Customer Rating Analysis -----")
print(f"Number of Reviews: {n}")
print(f"Average Rating: {mean_rating:.3f}")
print(f"{int(confidence_level*100)}% Confidence Interval: ({lower_ci:.3f}, {upper_ci:.3f})")
print(f"Margin of Error: ±{margin_of_error:.3f}")
