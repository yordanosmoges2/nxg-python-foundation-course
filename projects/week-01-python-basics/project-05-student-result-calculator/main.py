
# Student Information and Result Calculator
# NXG Python Foundation Course

# Display the academy heading
print("======================================")
print("          NXG TECH ACADEMY")
print("    STUDENT RESULT CALCULATOR")
print("======================================")

# Collect student information
student_name = input("Enter student name: ")
student_id = input("Enter student ID: ")
course = input("Enter course name: ")

# Collect three examination scores
score1 = float(input("Enter first exam score: "))
score2 = float(input("Enter second exam score: "))
score3 = float(input("Enter third exam score: "))

# Calculate total and average scores
number_of_exams = 3
total_score = score1 + score2 + score3
average_score = total_score / number_of_exams

# Set the pass mark
pass_mark = 50

# Check whether the student passed
is_passed = average_score >= pass_mark

# Determine the final result
if is_passed:
    result = "PASS"
else:
    result = "FAIL"

# Display the student result report
print("\n======================================")
print("         STUDENT RESULT REPORT")
print("======================================")

print(f"Student Name: {student_name}")
print(f"Student ID: {student_id}")
print(f"Course: {course}")

print("\n--- Examination Scores ---")
print(f"First Exam: {score1}")
print(f"Second Exam: {score2}")
print(f"Third Exam: {score3}")

print("\n--- Final Result ---")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")
print(f"Pass Mark: {pass_mark}")
print(f"Result: {result}")

print("======================================")
