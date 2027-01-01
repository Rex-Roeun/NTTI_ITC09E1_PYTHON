# ============================================
# Task 09: TypeError
# Objective: Work with different data types
# ============================================

student_name = "Dara"
student_age = 20

print("Student:", student_name)
print("Age: " + student_age)


# TODO:
# 1. Run the program.
# 2. Identify the TypeError.
# 3. Explain the cause.
# 4. Correct the code using str() or f-string.

# Student: Dara
# Traceback (most recent call last):
#   ...
# TypeError: can only concatenate str (not "int") to str


# print("Age: " + student_age) => print(f"Age: {student_age}") or print("Age: " + str(student_age)) it's str
