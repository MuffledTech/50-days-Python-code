def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

# Get input from the user
number_str = input("Enter a non-negative integer: ")

# Convert input to integer and handle invalid inputs
try:
    number = int(number_str)
    result = factorial(number)
    print(f"The factorial of {number} is {result}")
except ValueError:
    print("Invalid input. Please enter an integer.")
