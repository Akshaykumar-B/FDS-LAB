import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

df = pd.read_csv("houses.csv")

x = df[['size']]
y = df['price']

print("First 5 rows:")
print(df.head())

correlation = df['size'].corr(df['price'])
print("\nCorrelation between size and price:", correlation)

plt.scatter(df['size'], df['price'])
plt.xlabel("House Size (sqft)")
plt.ylabel("House Price")
plt.title("Bivariate Analysis: Size vs Price")
plt.grid(True)
plt.show()

X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print("\nModel Performance:")
print("R² Score:", r2)
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

size_input = float(input("\nEnter house size (sqft) to predict price: "))
new_data = np.array([[size_input]])
predicted_price = model.predict(new_data)[0]
print("Predicted House Price:", predicted_price)
