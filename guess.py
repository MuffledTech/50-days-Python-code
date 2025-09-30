import random

def play_game():
    number = random.randint(1, 100)
    print("🎯 Guess a number between 1 and 100.")
    
    for attempts in range(1, 9):
        try:
            guess = int(input(f"Attempt {attempts}/8: "))
            if guess < number: print("Too low!")
            elif guess > number: print("Too high!")
            else: return print(f"🎉 You got it in {attempts} attempt(s)!")
        except ValueError:
            print("Invalid number!")
    print(f"😢 Out of attempts. The number was {number}.")

while input("Play a game? (yes/no): ").lower() == "yes":
    play_game()
print("Thanks for playing!")
