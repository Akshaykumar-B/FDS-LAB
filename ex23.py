import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Sample clinical trial data
# Control group (placebo) results
control_group = np.array([5.1, 5.3, 5.0, 5.4, 5.2, 5.1, 5.5, 5.3])

# Treatment group (new drug) results
treatment_group = np.array([6.0, 6.2, 6.1, 6.3, 6.4, 6.2, 6.1, 6.5])

# Hypothesis Testing: Independent Two-Sample t-test
t_stat, p_value = stats.ttest_ind(treatment_group, control_group)

# Means for visualization
control_mean = np.mean(control_group)
treatment_mean = np.mean(treatment_group)

# Print results
print("----- Clinical Trial Hypothesis Testing -----")
print(f"Control Group Mean: {control_mean:.3f}")
print(f"Treatment Group Mean: {treatment_mean:.3f}")
print(f"T-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.6f}")

# Visualization
groups = ['Control', 'Treatment']
means = [control_mean, treatment_mean]

plt.figure(figsize=(6,4))
plt.bar(groups, means)
plt.title(f"Mean Comparison (P-value = {p_value:.4f})")
plt.ylabel("Average Response Value")
plt.grid(axis='y', linestyle='--')

plt.show()
