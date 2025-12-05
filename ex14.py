import pandas as pd

# -----------------------------
# Sample DataFrame (example)
# -----------------------------
sales_data = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106, 107],
    "age": [25, 30, 22, 25, 40, 30, 22],
    "purchase_amount": [200, 150, 300, 120, 500, 180, 220]
})

# -----------------------------
# Frequency distribution of ages
# -----------------------------
age_frequency = sales_data["age"].value_counts()

print("Frequency Distribution of Customer Ages:")
print(age_frequency)
