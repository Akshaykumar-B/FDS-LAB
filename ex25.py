from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import numpy as np

# Load Iris dataset
iris = load_iris()
X = iris.data      # features
y = iris.target    # labels
target_names = iris.target_names  # species names

# Train Decision Tree model
model = DecisionTreeClassifier()
model.fit(X, y)

print("Enter measurements of the Iris flower:")

# User inputs
sepal_length = float(input("Sepal length (cm): "))
sepal_width = float(input("Sepal width (cm): "))
petal_length = float(input("Petal length (cm): "))
petal_width = float(input("Petal width (cm): "))

# Convert inputs to array
new_flower = np.array([[sepal_length, sepal_width, petal_length, petal_width]])

# Prediction
prediction = model.predict(new_flower)

print("\n----- Prediction Result -----")
print("The predicted species is:", target_names[prediction[0]])

