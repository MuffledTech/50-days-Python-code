# String Handling in Python

text = "Hello Python World"
print("Original String:", text)

# 1. Length of string
print("Length of string:", len(text))

# 2. Access characters (indexing)
print("First character:", text[0])
print("Last character:", text[-1])

# 3. Slicing
print("First 5 characters:", text[:5])
print("From 6th to end:", text[6:])

# 4. Changing case
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title case:", text.title())
print("Swap case:", text.swapcase())

# 5. Searching
print("Does it contain 'Python'? :", "Python" in text)
print("Index of 'World':", text.find("World"))

# 6. Replacing
print("Replace Python with Java:", text.replace("Python", "Java"))

# 7. Splitting and joining
words = text.split(" ")
print("Split into list:", words)
print("Join with - :", "-".join(words))

# 8. Removing spaces
extra_spaces = "   Hello   "
print("Original with spaces:", repr(extra_spaces))
print("After strip():", repr(extra_spaces.strip()))

# 9. Checking types
print("Is it numeric?", text.isnumeric())
print("Is '12345' numeric?", "12345".isnumeric())

# 10. String formatting
name = "Suresh"
age = 20
print(f"My name is {name} and I am {age} years old.")
