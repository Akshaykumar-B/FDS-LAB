import numpy as np

# Sample 4x4 marks matrix (rows: students, columns: subjects)
student_scores = np.array([
    [85, 78, 92, 74],
    [88, 90, 85, 80],
    [76, 84, 80, 88],
    [90, 92, 89, 85]
])

# Calculate average score for each subject (mean along rows → axis=0)
subject_averages = np.mean(student_scores, axis=0)

# Display averages
print("Average scores for each subject:", subject_averages)

# List of subjects
subjects = ["Math", "Science", "English", "History"]

# Identify subject with highest average score
highest_avg_subject = subjects[np.argmax(subject_averages)]
print("Subject with highest average score:", highest_avg_subject)
