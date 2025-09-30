import math  # we use this to get square root

print("Quadratic Equation: ax² + bx + c = 0")

# get numbers from user
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

# find discriminant
d = b*b - 4*a*c

# check and show roots
if d > 0:
    r1 = (-b + math.sqrt(d)) / (2*a)
    r2 = (-b - math.sqrt(d)) / (2*a)
    print("Two real roots:")
    print("Root 1 =", r1)
    print("Root 2 =", r2)

elif d == 0:
    r = -b / (2*a)
    print("One real root:")
    print("Root =", r)

else:
    print("No real roots (they are complex).")
