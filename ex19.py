import numpy as np
from scipy import stats

drug_group = [12, 15, 10, 14, 16, 11, 13, 18, 17, 15, 14, 12, 16, 15, 13, 17, 14, 12, 11, 16,
              15, 14, 13, 12, 15]

placebo_group = [5, 7, 6, 8, 7, 6, 5, 9, 6, 7, 8, 6, 7, 6, 5, 6, 7, 5, 8, 6,
                 7, 6, 5, 7, 6]

drug_mean = np.mean(drug_group)
placebo_mean = np.mean(placebo_group)

drug_ci = stats.t.interval(confidence=0.95, df=len(drug_group)-1, loc=drug_mean, scale=stats.sem(drug_group))
placebo_ci = stats.t.interval(confidence=0.95, df=len(placebo_group)-1, loc=placebo_mean, scale=stats.sem(placebo_group))

print("95% CI for Drug Group:", drug_ci)
print("95% CI for Placebo Group:", placebo_ci)
