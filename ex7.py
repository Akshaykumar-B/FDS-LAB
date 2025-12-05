import pandas as pd
order_data = pd.DataFrame({
    "customer_id": [101, 102, 101, 103, 102, 104],
    "order_date": [
        "2025-01-05",
        "2025-01-06",
        "2025-01-07",
        "2025-01-10",
        "2025-01-12",
        "2025-01-14"
    ],
    "product_name": ["Laptop", "Mouse", "Keyboard", "Laptop", "Mouse", "Monitor"],
    "order_quantity": [1, 2, 1, 1, 3, 1]
})
# 1. Total number of orders per customer
total_orders = order_data.groupby("customer_id").size()

# 2. Average order quantity per product
avg_order_qty = order_data.groupby("product_name")["order_quantity"].mean()

# 3. Earliest and latest order dates
order_data["order_date"] = pd.to_datetime(order_data["order_date"])
earliest = order_data["order_date"].min()
latest = order_data["order_date"].max()

print("Total Orders per Customer:\n", total_orders)
print("\nAverage Quantity per Product:\n", avg_order_qty)
print("\nEarliest Order Date:", earliest)
print("Latest Order Date:", latest)
total_orders_per_customer = order_data.groupby("customer_id").size()
print(total_orders_per_customer)
avg_quantity_per_product = order_data.groupby("product_name")["order_quantity"].mean()
print(avg_quantity_per_product)
order_data["order_date"] = pd.to_datetime(order_data["order_date"], errors="coerce")
