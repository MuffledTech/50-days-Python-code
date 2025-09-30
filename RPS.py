import random

choices = ["rock", "paper", "scissors"]
user_Score = 0
computer_Score = 0

for _ in range(3):
    user = input("Choose rock, paper, or scissors: ").lower()
    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    if user == computer:
        pass
    elif (user == "rock" and computer == "scissors") or \
        (user == "paper" and computer == "rock") or \
        (user == "scissors" and computer == "paper"):
        user_Score += 1
    else:
        computer_Score += 1

if user_Score > computer_Score:
    print("You win!")
elif user_Score < computer_Score:
    print("Computer wins!")
else:
    print("It's a tie!")
