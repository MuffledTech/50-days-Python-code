# Geometric Sum Calculator

# Take inputs from user
a = float(input("Enter the first term (a): "))
r = float(input("Enter the common ratio (r): "))
n = int(input("Enter the number of terms (n): "))

# Calculate geometric sum
if r == 1:
    # if ratio is 1, sum is simply a*n
    total = a * n
else:
    total = a * (1 - r**n) / (1 - r)

# Show result
print(f"\nThe geometric sum of {n} terms is: {total}")
