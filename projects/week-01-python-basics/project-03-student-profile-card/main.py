
# Student Profile Card
# NXG Python Foundation Course

# Get student information and remove extra spaces
full_name = input("Please enter your name: ").strip()
course = input("Please enter your course: ").strip()

# Check if the user entered both name and course
if full_name and course:

    # Convert the name to uppercase and lowercase
    capital_name = full_name.upper()
    small_name = full_name.lower()

    # Count characters with and without spaces
    total_characters = len(full_name)
    letters = len(full_name.replace(" ", ""))

    # Get the first and last letters of the name
    first_letter = full_name[0]
    last_letter = full_name[-1]

    # Replace the placeholder with the student's course
    message = "I am currently studying COURSE."
    message = message.replace("COURSE", course)

    # Display the student profile card header
    print("\n====================================")
    print("       MY STUDENT PROFILE CARD")
    print("          NXG TECH ACADEMY")
    print("====================================")

    # Display student information
    print(f"Full Name: {full_name}")
    print(f"Course: {course}")

    # Display the results of string operations
    print("\n--- Name Analysis ---")
    print(f"Capital Letters: {capital_name}")
    print(f"Small Letters: {small_name}")
    print(f"Total Characters: {total_characters}")
    print(f"Characters Without Spaces: {letters}")
    print(f"First Letter: {first_letter}")
    print(f"Last Letter: {last_letter}")

    # Display the student's learning message
    print("\n--- Learning Journey ---")
    print(message)

    # Display a personalized welcome message
    print(f"\nWelcome, {full_name}!")
    print(f"Enjoy your learning journey in {course}.")
    print("====================================")

# Display an error message if the input is empty
else:
    print("Please provide both your name and course.")
