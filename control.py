# Control Flow in Python (Beginner Friendly)

# Example 1: If / Else
age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult ✅")
else:
    print("You are a minor ❌")


# Example 2: If / Elif / Else
number = int(input("\nEnter a number: "))

if number > 0:
    print("The number is Positive")
elif number < 0:
    print("The number is Negative")
else:
    print("The number is Zero")


# Example 3: For Loop
print("\nCounting from 1 to 5 using a for loop:")
for i in range(1, 6):
    print(i)


# Example 4: While Loop
print("\nGuess the secret number game!")
secret = 7
guess = 0

while guess != secret:
    guess = int(input("Enter your guess (1-10): "))
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print("🎉 Correct! You guessed the secret number.")
