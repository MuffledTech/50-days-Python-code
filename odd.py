# Sum of odd numbers between a given start and end

# take input
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

# initialize sum
odd_sum = 0

# loop through the range
for num in range(start, end + 1):
    if num % 2 != 0:   # check odd
        odd_sum += num

# output the result
print(f"The sum of all odd numbers from {start} to {end} is: {odd_sum}")
