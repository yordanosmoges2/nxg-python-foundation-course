# Project P3.7 - Login Eligibility

# Store registered user information
VALID_USER = "hana"
registered = True

# Collect user information
username = input("Username: ").strip().lower()
active = input("Active account? (y/n): ").strip().lower() == "y"

# Check login eligibility
if username == VALID_USER and registered and active:
    print("Access granted")

elif username != VALID_USER:
    print("Access refused: incorrect username")

elif not registered:
    print("Access refused: user is not registered")

elif not active:
    print("Access refused: account is not active")