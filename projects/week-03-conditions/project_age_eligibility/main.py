# Project P3.4 - Age Eligibility Checker

# Collect applicant information
name = input("What is your name? ")
age = int(input("How old are you? "))

# Calculate the remaining years
N = 18 - age

# Check eligibility
if age >= 18:
    print(f"{name}, you are eligible.")
else:
    print(f"{name}, you can apply in {N} year(s).")