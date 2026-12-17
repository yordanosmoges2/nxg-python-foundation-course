
# Project P3.2 - Speed Camera
# NXG Python Foundation Course

# Set the maximum speed limit
speed_limit = 60

# Ask the user to enter the vehicle's speed
speed = float(input("Speed (km/h): "))

# Check if the vehicle exceeds the speed limit
if speed > speed_limit:
    excess_speed = speed - speed_limit
    print(f"Over the limit by {excess_speed} km/h")

# Always display this message
print("Reading saved")
