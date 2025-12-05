from sklearn.tree import DecisionTreeRegressor
import numpy as np

data = np.array([
    [50000, 5, 0, 0, 400000],
    [30000, 3, 1, 1, 650000],
    [80000, 8, 0, 0, 250000],
    [20000, 2, 2, 1, 900000],
    [60000, 6, 1, 0, 500000],
    [15000, 1, 2, 2, 1200000],
    [70000, 7, 0, 1, 320000],
    [45000, 4, 1, 2, 700000]
])

X = data[:, :-1]
y = data[:, -1]

model = DecisionTreeRegressor(random_state=0)
model.fit(X, y)

feature_names = np.array(["mileage", "age", "brand", "engine_type"])

print("Enter new car details:")
mileage = float(input("Enter mileage (in km): "))
age = float(input("Enter age of car (in years): "))
brand = int(input("Enter brand index (0 = BrandA, 1 = BrandB, 2 = BrandC): "))
engine_type = int(input("Enter engine type index (0 = Petrol, 1 = Diesel, 2 = Electric): "))

new_car = np.array([[mileage, age, brand, engine_type]])

predicted_price = model.predict(new_car)[0]

print("\n----- Car Price Prediction Result -----")
print(f"Predicted Car Price: ₹{predicted_price:,.2f}")

tree = model.tree_
node_indicator = model.decision_path(new_car)
leaf_id = model.apply(new_car)[0]

print("\n----- Decision Path -----")
for node_id in node_indicator.indices:
    if node_id == leaf_id:
        continue
    feature_index = tree.feature[node_id]
    threshold = tree.threshold[node_id]
    value = new_car[0, feature_index]
    if value <= threshold:
        comparison = "<="
    else:
        comparison = ">"
    print(f"If {feature_names[feature_index]} = {value:.2f} {comparison} {threshold:.2f}")

print(f"Reached leaf node {leaf_id} → Predicted price: ₹{predicted_price:,.2f}")
