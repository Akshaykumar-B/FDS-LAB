import pandas as pd

# -----------------------------
# SAMPLE SALES DATA (PAST MONTH)
# -----------------------------
sales_data = pd.DataFrame({
    "product_name": [
        "Laptop", "Mouse", "Keyboard", "Monitor", "Laptop",
        "Mouse", "Laptop", "Keyboard", "Monitor", "Mouse",
        "Headphones", "Headphones", "Laptop", "Keyboard"
    ],
    "quantity_sold": [5, 12, 8, 4, 7, 10, 6, 5, 3, 8, 15, 9, 4, 7]
})

print("===== SAMPLE SALES DATA =====")
print(sales_data)
print("\n")

# -----------------------------
# TOP 5 MOST SOLD PRODUCTS
# -----------------------------
top_5_products = (
    sales_data.groupby("product_name")["quantity_sold"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("===== TOP 5 MOST SOLD PRODUCTS =====")
print(top_5_products)
