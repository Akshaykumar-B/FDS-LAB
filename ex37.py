import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("study_scores.csv")

print("First 5 rows of data:")
print(df.head())

# Extract columns
study_time = df['study_time']
exam_score = df['score']

# Calculate correlation
correlation = study_time.corr(exam_score)
print("\n----- Correlation Analysis -----")
print(f"Correlation between study time and exam score: {correlation:.4f}")

# Scatter plot
plt.scatter(study_time, exam_score, c='blue', marker='o')
plt.title("Scatter Plot: Study Time vs Exam Score")
plt.xlabel("Study Time (hours)")
plt.ylabel("Exam Score")
plt.grid(True)
plt.show()

# Line plot
plt.plot(study_time, exam_score, marker='o')
plt.title("Line Plot: Study Time vs Exam Score")
plt.xlabel("Study Time (hours)")
plt.ylabel("Exam Score")
plt.grid(True)
plt.show()

# Histogram for score distribution
plt.hist(exam_score, bins=8)
plt.title("Histogram of Exam Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# Box plot to examine score spread
plt.boxplot(exam_score)
plt.title("Box Plot of Exam Scores")
plt.ylabel("Score")
plt.grid(True)
plt.show()
