from sklearn.neighbors import KNeighborsClassifier
import numpy as np

# Sample dataset (replace with real dataset)
# Each row = patient symptoms, Last column = label (0 = no condition, 1 = condition)
data = np.array([
    [45, 1, 120, 0],
    [50, 0, 140, 1],
    [30, 1, 110, 0],
    [60, 1, 150, 1],
    [35, 0, 130, 0],
    [55, 1, 160, 1]
])

# Separate features (X) and labels (y)
X = data[:, :-1]   # all columns except last
y = data[:, -1]    # last column (labels)

# Ask user for input features (example: Age, Symptom Present?, Blood Pressure)
print("Enter new patient details:")
age = float(input("Enter age: "))
symptom = float(input("Enter symptom presence (1 for yes, 0 for no): "))
bp = float(input("Enter blood pressure level: "))

# Convert to numpy array
new_patient = np.array([[age, symptom, bp]])

# Ask for k value
k = int(input("Enter the value of k (number of neighbors): "))

# Train KNN model
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X, y)

# Prediction
prediction = knn.predict(new_patient)

print("\n----- Diagnosis Result -----")
if prediction[0] == 1:
    print("The patient is predicted to have the medical condition.")
else:
    print("The patient is predicted NOT to have the medical condition.")
