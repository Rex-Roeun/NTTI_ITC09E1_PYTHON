# ============================================
# Task 15: Student Score Management System
# Objective: Handle multiple exceptions
# ============================================

# ============================================
# Task 15: Student Score Management System
# Objective: Handle multiple exceptions
# ============================================

# TODO 1: Ask the user to enter the student name
name = input("Enter student name: ")

# TODO 2: Ask the user to enter the number of subjects
while True:
    # TODO 6: Handle ValueError using try-except
    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects >= 0:
            break
        print("Error: Number of subjects cannot be negative.")
    except ValueError:
        print("Error: Please enter a whole number.")

# TODO 3: Create an empty list to store scores
scores = []

print()

# TODO 4: Use a loop to input scores for each subject
for i in range(num_subjects):
    while True:
        try:
            score = float(input(f"Enter score for subject {i + 1}: "))

            # TODO 5: Validate that each score is between 0 and 100
            if 0 <= score <= 100:
                scores.append(score)
                break
            print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")

# TODO 7: Handle ZeroDivisionError
try:
    # TODO 8: Calculate total score
    total = sum(scores)

    # TODO 9: Calculate average score
    average = total / num_subjects

except ZeroDivisionError:
    print("Error: Cannot calculate an average with zero subjects.")

else:
    # TODO 10: Determine the student's grade using if-elif-else
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    elif average >= 50:
        grade = "E"
    else:
        grade = "F"

    # TODO 11: Display the student report
    print()
    print("====================================")
    print("      STUDENT SCORE REPORT")
    print("====================================")
    print("Student Name:", name)
    print("Number of Subjects:", num_subjects)
    print(f"Total Score: {total:g}")
    print("Average Score:", round(average, 2))
    print("Grade:", grade)
    print("====================================")


# Grading Criteria:
#
# Average Score     Grade
# 90 - 100          A
# 80 - 89           B
# 70 - 79           C
# 60 - 69           D
# 50 - 59           E
# Below 50          F


# Expected Output:
#
# Enter student name: Dara
# Enter number of subjects: 3
#
# Enter score for subject 1: 80
# Enter score for subject 2: 90
# Enter score for subject 3: 85
#
# ====================================
#       STUDENT SCORE REPORT
# ====================================
# Student Name: Dara
# Number of Subjects: 3
# Total Score: 255
# Average Score: 85.0
# Grade: B
# ====================================