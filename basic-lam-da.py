#lambda is a small anonymous function

#Normal function
def add(x, y):
    return x + y
print(add(2, 3))

# Lambda function
add_Lambda = lambda x, y: x + y
print(add_Lambda(2, 3))

# Basic lambda example
square = lambda x: x ** 2
print("Square of 4:", square(4))

# Lambda with two arguments
multiply = lambda a, b: a * b
print("3 multiplied by 5:", multiply(3, 5))

# Lambda inside map() to square each number in a list
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print("Squares using map and lambda:", squares)

# Lambda inside filter() to filter even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers using filter and lambda:", evens)

# Lambda inside sorted() to sort tuples by second element
pairs = [(1, 5), (2, 1), (3, 7), (4, 2)]
sorted_pairs = sorted(list(map(lambda x: x[1], pairs)))
#OR use sorted(pairs, key=lambda x: x[1])
print("Sorted by second element:", sorted_pairs)
