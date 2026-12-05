
# NXG Course Management & Student Score Analyzer
# Python Foundation Project 04

# PART A: COURSE MANAGEMENT

# Create a list of five courses
courses = [
    "Python Programming",
    "Computer Networking",
    "Database Management",
    "Software Engineering",
    "Web Development"
]

print("===== COURSE MANAGEMENT =====")

# Display the original course list
print("Original Courses:", courses)

# Display the third course
print("Third Course:", courses[2])

# Add a new course
courses.append("Artificial Intelligence")
print("After Adding:", courses)

# Remove the first course
courses.pop(0)
print("After Removing:", courses)

# Sort courses alphabetically
courses.sort()

# Display the final course list
print("\nCourses in Alphabetical Order:")
print(courses)


# PART B: STUDENT SCORE ANALYZER

# Create a list of five student scores
scores = [82, 91, 76, 89, 97]

# Calculate the score statistics
highest_score = max(scores)
lowest_score = min(scores)
total_score = sum(scores)
average_score = sum(scores) / len(scores)

# Display the student score report
print("\n===== STUDENT SCORE REPORT =====")

print("Student Scores:", scores)
print("Number of Students:", len(scores))
print("Highest Score:", highest_score)
print("Lowest Score:", lowest_score)
print("Total Score:", total_score)
print("Average Score:", average_score)

print("================================")
