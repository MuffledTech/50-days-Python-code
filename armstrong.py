# Ask the user for a number
num = int(input("Enter a number: "))

# Convert the number to string to count digits
num_str = str(num)
num_digits = len(num_str)

# Calculate the sum of digits raised to the power of num_digits
sum_of_powers = sum(int(digit) ** num_digits for digit in num_str)

# Check if the number is Armstrong
if num == sum_of_powers:
    print(f"{num} is an Armstrong number!")
else:
    print(f"{num} is not an Armstrong number.")


# Shorter version
n = int(input("Enter a number: "))
s = sum(int(d)**len(str(n)) for d in str(n))
print("Armstrong!" if n == s else "Not Armstrong.")
