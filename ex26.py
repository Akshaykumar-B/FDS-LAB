from sklearn.linear_model import LinearRegression
import numpy as np

# Sample dataset (Example dataset – replace with real housing dataset)
# Columns: [Area (sqft), Bedrooms, Location Index]  --> Price
data = np.array([
    [1200, 3, 1, 300000],
    [1500, 4, 2, 380000],
    [900,  2, 0, 200000],
    [2000, 4, 2, 450000],
    [1800, 3, 1, 400000],
    [1000, 2, 1, 220000]
])

# Separate features (X) and price labels (y)
X = data[:, :-1]  
y = data[:, -1]

# Train Linear Regression Model
model = LinearRegression()
model.fit(X, y)

print("Enter new house details:")

# User input features
area = float(input("Enter area in square feet: "))
bedrooms = int(input("Enter number of bedrooms: "))
location = int(input("Enter location index (0 = low, 1 = medium, 2 = high): "))

# Prepare input array
new_house = np.array([[area, bedrooms, location]])

# Predict price
predicted_price = model.predict(new_house)

print("\n----- Housing Price Prediction Result -----")
print(f"Predicted House Price: ₹{predicted_price[0]:,.2f}")
