# Ask the user to enter two numbers
first_number = float(input("First number: "))
second_number = float(input("Second number: "))

# Compare the two numbers
if first_number > second_number:
    print(f"{first_number} is greater than {second_number}")

elif second_number > first_number:
    print(f"{second_number} is greater than {first_number}")

# If neither number is greater, they are equal
else:
    print("Both numbers are equal")