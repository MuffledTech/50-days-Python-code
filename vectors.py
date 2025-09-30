import math

# Function to calculate magnitude of a vector
def magnitude(x, y):
    return math.sqrt(x**2 + y**2)

# Function to calculate angle of a vector (in degrees)
def angle(x, y):
    return math.degrees(math.atan2(y, x))

# Input first vector
x1 = float(input("Enter x-component of first vector: "))
y1 = float(input("Enter y-component of first vector: "))

# Input second vector
x2 = float(input("Enter x-component of second vector: "))
y2 = float(input("Enter y-component of second vector: "))

# Calculate resultant components
Rx = x1 + x2
Ry = y1 + y2

# Calculate magnitude and angle of resultant
R_mag = magnitude(Rx, Ry)
R_angle = angle(Rx, Ry)

# Display results
print(f"\nResultant vector components: Rx = {Rx}, Ry = {Ry}")
print(f"Magnitude of resultant vector: {R_mag:.2f}")
print(f"Direction of resultant vector: {R_angle:.2f} degrees from x-axis")
