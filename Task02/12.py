# ============================================
# Task 12: IndexError
# Objective: Access elements in a List
# ============================================

students = ["Dara", "Sok", "Vanna"]

print("Student 1:", students[0])
print("Student 2:", students[1])
print("Student 3:", students[2])
print("Student 4:", students[3])


# TODO:
# 1. Identify the IndexError.
# 2. Explain how list indexing works.
# 3. Use len() to check the list length.
# 4. Correct the code.


# Student 1: Dara
# Student 2: Sok
# Student 3: Vanna
# Traceback (most recent call last):
#   ...
# IndexError: list index out of range

# if we want to see the result students we use method like that:
# print("Number of students:", len(students))

# for i in range(len(students)):
#     print(f"Student {i + 1}:", students[i])