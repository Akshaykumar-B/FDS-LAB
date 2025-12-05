from scipy import stats

# example conversion rate data
design_A = [0.12, 0.15, 0.14, 0.13, 0.16, 0.11, 0.17]
design_B = [0.18, 0.21, 0.19, 0.17, 0.22, 0.20, 0.23]

t_stat, p_value = stats.ttest_ind(design_A, design_B)

print("t-statistic:", t_stat)
print("p-value:", p_value)
