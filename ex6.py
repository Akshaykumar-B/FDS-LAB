import numpy as np

# Given data
prices = np.array([100, 50, 30])      # item prices
quantities = np.array([2, 1, 3])      # item quantities

discount_rate = 10  # 10%
tax_rate = 5        # 5%

# Step 1: Total before discount
total_price = np.sum(prices * quantities)

# Step 2: Apply discount
discount_amount = total_price * (discount_rate / 100)
price_after_discount = total_price - discount_amount

# Step 3: Apply tax
tax_amount = price_after_discount * (tax_rate / 100)
final_amount = price_after_discount + tax_amount

print("Total Price Before Discount:", total_price)
print("Discount Amount:", discount_amount)
print("Price After Discount:", price_after_discount)
print("Tax Amount:", tax_amount)
print("Final Amount:", final_amount)
