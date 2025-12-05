import pandas as pd
import matplotlib.pyplot as plt

# Sample DataFrame
df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [120, 150, 180, 170, 210, 250]
})

print(df)
df.plot(x="Month", y="Sales", kind="line", marker="o", figsize=(8,5), title="Monthly Sales - Line Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.show()
df.plot(x="Month", y="Sales", kind="bar", color="orange", figsize=(8,5), title="Monthly Sales - Bar Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
df.plot(x="Month", y="Sales", kind="scatter", color="red", figsize=(8,5), title="Monthly Sales - Scatter Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
