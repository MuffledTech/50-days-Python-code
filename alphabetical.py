# Ask the user to enter words separated by commas
user_input = input("Enter words separated by commas: ")

# Split the input into a list of words
words = user_input.split(",")

# Remove extra spaces around each word
words = [word.strip() for word in words]

# Sort the words in alphabetical order
words.sort()

# Print the sorted list
print("Words in alphabetical order:")
for word in words:
    print(word)
