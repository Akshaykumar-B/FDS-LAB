from sklearn.linear_model import LogisticRegression
import numpy as np

# Sample dataset (replace with real telecom churn dataset)
# Columns: [usage_minutes, contract_duration, service_calls] --> churn_label (0/1)
data = np.array([
    [300, 12, 2, 0],
    [500, 24, 1, 0],
    [100,  6, 5, 1],
    [200,  3, 7, 1],
    [450, 18, 3, 0],
    [120,  2, 6, 1],
    [350, 12, 4, 0]
])

# Separate features (X) and labels (y)
X = data[:, :-1]   # feature values
y = data[:, -1]    # churn label (0 or 1)

# Train Logistic Regression Model
model = LogisticRegression()
model.fit(X, y)

print("Enter new customer details:")

# User input features
usage_minutes = float(input("Enter usage minutes: "))
contract_duration = float(input("Enter contract duration (months): "))
service_calls = float(input("Enter number of customer service calls: "))

# Prepare input array
new_customer = np.array([[usage_minutes, contract_duration, service_calls]])

# Predict churn probability & class
prediction = model.predict(new_customer)
probability = model.predict_proba(new_customer)[0][1]  # churn probability

print("\n----- Customer Churn Prediction Result -----")
if prediction[0] == 1:
    print("Prediction: The customer is likely to CHURN (leave the company).")
else:
    print("Prediction: The customer is NOT likely to churn (will stay).")

print(f"Churn Probability: {probability*100:.2f}%")
