# 1. Creating variables
name = "John"        # string
age = 25             # integer
height = 5.9         # float
is_student = True    # boolean

# 2. Printing variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student?", is_student)

# 3. Changing variables
age = age + 1
height = height + 0.1
is_student = False

print("\nAfter updating values:")
print("Age:", age)
print("Height:", height)
print("Is student?", is_student)

# 4. Combining variables
greeting = "Hello, " + name
info = f"{name} is {age} years old and {height} ft tall."

print("\nCombined info:")
print(greeting)
print(info)

# 5. Checking variable types
print("\nVariable types:")
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of is_student:", type(is_student))
print("Type of greeting:", type(greeting))
print("Type of info:", type(info))