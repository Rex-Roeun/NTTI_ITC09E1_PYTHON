# ============================================
# Task 04: Arithmetic Operators
# Objective: Calculate total price and discount
# ============================================

product_name = "Laptop"
unit_price = 500
quantity = 2
discount_rate = 0.10

# TODO 1: Calculate total price
total_price = unit_price * quantity
# TODO 2: Calculate discount amount
discount_amount = total_price * discount_rate
# TODO 3: Calculate final price
final_price = total_price - discount_amount

# TODO 4: Display the calculation results
print("Product Name:", product_name)
print(f"Unit Price: ${unit_price:.2f}")
print("Quantity:", quantity)
print(f"Total Price: ${total_price:.2f}")
print(f"Discount ({discount_rate:.0%}): ${discount_amount:.2f}")
print(f"Final Price: ${final_price:.2f}")

# Expected Output:
# Product Name: Laptop
# Unit Price: $500
# Quantity: 2
# Total Price: $1000
# Discount: $100
# Final Price: $900