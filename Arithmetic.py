# Program to calculate arithmetic sequence and its sum

# Get inputs from user
a = float(input("Enter the first term (a): "))
d = float(input("Enter the common difference (d): "))
n = int(input("Enter the number of terms (n): "))

# Calculate nth term
nth_term = a + (n - 1) * d

# Calculate sum of n terms
sum_n = (n / 2) * (2 * a + (n - 1) * d)

# Print results
print(f"\nThe {n}th term of the sequence is: {nth_term}")
print(f"The sum of first {n} terms is: {sum_n}")

# (Optional) Print the sequence itself
sequence = [a + i * d for i in range(n)]
print(f"The sequence is: {sequence}")
