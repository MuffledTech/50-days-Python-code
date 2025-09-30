# Sum of N natural numbers

# Ask the user for a positive number
n = int(input("Enter a positive number: "))

# Initialize a variable to store the sum
total = 0

# Use a for-loop to add numbers from 1 to n
for i in range(1, n + 1):
    total += i  # same as total = total + i

# Show the result
print(f"The sum of numbers from 1 to {n} is {total}.")
