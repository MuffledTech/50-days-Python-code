# File Handling in Python - A Simple Example
# 1. Writing to a file
with open("index.txt", "w") as file:
    file.write("Hello, this is the first line.")
    file.write("Python file handling is easy!")

print("Step 1: File created and data written.")

# 2. Reading the file
with open("index.txt", "r") as file:
    content = file.read()

print("\nStep 2: Reading file content:")
print(content)

# 3. Appending new content
with open("index.txt", "a") as file:
    file.write("This line was added later.")

print("\nStep 3: Appended new content.")

# 4. Reading line by line
with open("index.txt", "r") as file:
    print("Step 4: Reading line by line:")
    for line in file:
        print(line.strip())   # strip() removes extra newlines
