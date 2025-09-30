fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Initial list:", fruits)

fruits.append("Grapes")
fruits.insert(2, "Pineapple")
print("After adding:", fruits)

fruits.remove("Banana")
fruits.pop()
del fruits[1]
print("After removing:", fruits)

fruits[0] = "Strawberry"
print("After replacing first element:", fruits)

if "Mango" in fruits:
    print("Mango is in the list")

print("Iterating through list:")
for fruit in fruits:
    print(fruit)

print("Number of fruits:", len(fruits))

fruits.sort()
print("Sorted list:", fruits)

fruits.reverse()
print("Reversed list:", fruits)
