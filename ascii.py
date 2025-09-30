# Ask user for a character
char = input("Enter a single character: ")

# Check if input is valid (only one character)
if len(char) != 1:
    print("Please enter exactly one character.")
else:
    # Print ASCII value using ord()
    ascii_value = ord(char)
    print(f"The ASCII value of '{char}' is: {ascii_value}")
