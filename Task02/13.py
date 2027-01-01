# ============================================
# Task 13: KeyError
# Objective: Access Dictionary elements
# ============================================

student = {
    "name": "Dara",
    "age": 20,
    "score": 85
}

print("Name:", student["name"])
print("Age:", student["age"])
print("Grade:", student["grade"])


# TODO:
# 1. Identify the KeyError.
# 2. Explain why the key does not exist.
# 3. Add the missing key or use get().
# 4. Display all student information.

# Name: Dara
# Age: 20
# Traceback (most recent call last):
#   ...
# KeyError: 'grade'

# if we want make sure code is correct we can add: student["grade"] = "A" or print("Grade:", student.get("grade", "Not available"))