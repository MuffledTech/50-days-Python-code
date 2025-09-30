# Ask the user to enter numbers
input_str = input("Enter numbers separated by commas: ")

# Convert the input string to a list of integers
numbers = [int(num.strip()) for num in input_str.split(",")]

# Create empty lists for each group
ones = []
tens = []
hundreds = []

# Sort numbers into categories
for num in numbers:
    if num < 10:
        ones.append(num)
    elif num < 100:
        tens.append(num)
    else:
        hundreds.append(num)

# Print the sorted results
print("\n🔢 Sorted by Place Value:")
print("1s (0-9):", sorted(ones))
print("10s (10-99):", sorted(tens))
print("100s and above (100+):", sorted(hundreds))

if __name__ == "__main__":
    # This block is executed when the script is run directly
    print("\nThank you for using the sorting program!")