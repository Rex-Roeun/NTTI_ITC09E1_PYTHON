# ============================================
# Task 14: Exception Handling
# Objective: Build a safe division calculator
# ============================================

num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# TODO 1: Use try-except
try:
# TODO 2: Convert inputs into float
    first = float(num1)
    second = float(num2)
# TODO 3: Perform division
    result = first / second
# TODO 4: Handle ValueError
except ValueError:
    print("Error: Please enter valid numbers.")
# TODO 5: Handle ZeroDivisionError
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")  
# TODO 6: Display the result
else:
    print("Result:", result)

# Expected Output 1:
# Enter the first number: 100
# Enter the second number: 5
# Result: 20.0

# Expected Output 2:
# Enter the first number: 100
# Enter the second number: 0
# Error: Cannot divide by zero.

# Expected Output 3:
# Enter the first number: ABC
# Enter the second number: 5
# Error: Please enter valid numbers.