# Project P3.5 - Student Grade Calculator

# Collect student information
name = input("Enter student name: ")
score = float(input("Enter student score: "))

# Validate the score first
if score < 0 or score > 100:
    print("Invalid score")

# Determine the student's grade
elif score >= 90:
    print(f"{name} - Grade A (Excellent)")

elif score >= 80:
    print(f"{name} - Grade B (Very good)")

elif score >= 70:
    print(f"{name} - Grade C (Good)")

elif score >= 60:
    print(f"{name} - Grade D (Needs improvement)")

else:
    print(f"{name} - Grade F (Needs support)")# Project P3.5 - Student Grade Calculator

# Collect student information
name = input("Enter student name: ")
score = float(input("Enter student score: "))

# Validate the score first
if score < 0 or score > 100:
    print("Invalid score")

# Determine the student's grade
elif score >= 90:
    print(f"{name} - Grade A (Excellent)")

elif score >= 80:
    print(f"{name} - Grade B (Very good)")

elif score >= 70:
    print(f"{name} - Grade C (Good)")

elif score >= 60:
    print(f"{name} - Grade D (Needs improvement)")

else:
    print(f"{name} - Grade F (Needs support)")