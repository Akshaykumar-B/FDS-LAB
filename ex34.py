import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

df = pd.read_csv("patients.csv")

print("First 5 rows of dataset:")
print(df.head())

le = LabelEncoder()
df["gender"] = le.fit_transform(df["gender"])
df["outcome"] = le.fit_transform(df["outcome"])

X = df.drop("outcome", axis=1)
y = df["outcome"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

k = 5
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\n----- Model Evaluation -----")
print("Accuracy:  ", accuracy)
print("Precision: ", precision)
print("Recall:    ", recall)
print("F1-Score:  ", f1)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\n----- Predicted vs Actual -----")
results = pd.DataFrame({"Actual": y_test, "Predicted": y_pred})
print(results)
