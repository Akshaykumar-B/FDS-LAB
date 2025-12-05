import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame
df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Temperature": [24, 26, 29, 32, 34, 33, 31, 30, 29, 27, 25, 24],
    "Rainfall":    [12, 15, 20, 25, 40, 80, 120, 140, 90, 50, 25, 15]
})

print(df)
df.plot(x="Month", y="Temperature", kind="line",
        marker='o', color='red', figsize=(10,5),
        title="Monthly Temperature - Line Plot")

plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()
df.plot(x="Month", y="Rainfall", kind="scatter",
        color='blue', figsize=(10,5),
        title="Monthly Rainfall - Scatter Plot")

plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.grid(True)
plt.show()
