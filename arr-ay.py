# Python program to learn about arrays (lists) in detail

# Step 1: Create a list
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Initial list:", fruits)

# Step 2: Access elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Step 3: Add elements
fruits.append("Grapes")        # Add at the end
print("After appending Grapes:", fruits)

fruits.insert(2, "Pineapple")  # Insert at index 2
print("After inserting Pineapple at index 2:", fruits)

# Step 4: Remove elements
fruits.remove("Banana")        # Remove by value
print("After removing Banana:", fruits)

popped_fruit = fruits.pop()    # Remove last element
print("Popped fruit:", popped_fruit)
print("List after pop:", fruits)

del fruits[1]                  # Remove element by index
print("After deleting element at index 1:", fruits)

# Step 5: Replace elements
fruits[0] = "Strawberry"       # Replace first element
print("After replacing first fruit with Strawberry:", fruits)

# Step 6: Check if an element exists
if "Mango" in fruits:
    print("Mango is in the list")
else:
    print("Mango is not in the list")

# Step 7: Iterate through the list
print("Iterating through list:")
for fruit in fruits:
    print(fruit)

# Step 8: List length
print("Number of fruits in the list:", len(fruits))

# Step 9: Sort the list
fruits.sort()
print("Sorted list:", fruits)

# Step 10: Reverse the list
fruits.reverse()
print("Reversed list:", fruits)
