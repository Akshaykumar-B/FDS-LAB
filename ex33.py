import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# 1. Load dataset
df = pd.read_csv("cars.csv")

print("First 5 rows of the dataset:")
print(df.head())

# 2. Select features and target
# Change column names here based on your dataset
features = ['engine_size', 'horsepower', 'fuel_efficiency']
target = 'price'

X = df[features]
y = df[target]

# 3. Train–test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Build and train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Predict on test data
y_pred = model.predict(X_test)

# 6. Evaluate model performance
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print("\n----- Model Performance -----")
print(f"R² Score: {r2:.4f}")
print(f"MAE:      {mae:.2f}")
print(f"MSE:      {mse:.2f}")
print(f"RMSE:     {rmse:.2f}")

# 7. Feature importance (influence on price)
coefficients = model.coef_
intercept = model.intercept_

print("\n----- Feature Influence (Coefficients) -----")
for feature, coef in zip(features, coefficients):
    print(f"{feature}: {coef:.4f}")

print(f"\nModel Intercept: {intercept:.4f}")

# 8. Predict price for a new car from user input
print("\nEnter details of a new car to predict its price:")

engine_size = float(input("Engine size (e.g., in liters or cc): "))
horsepower = float(input("Horsepower: "))
fuel_efficiency = float(input("Fuel efficiency (e.g., km/l): "))

new_car = np.array([[engine_size, horsepower, fuel_efficiency]])
predicted_price = model.predict(new_car)[0]

print("\n----- Car Price Prediction -----")
print(f"Predicted Car Price: ₹{predicted_price:,.2f}")
