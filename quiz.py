print("🧠 Welcome to the Quiz Game!")

# List of questions
questions = [
    {"q": "What is the capital of Nepal?", "a": "kathmandu"},
    {"q": "What is 2 + 2?", "a": "4"},
    {"q": "Which planet is known as the Red Planet?", "a": "mars"},
    {"q": "Who developed Python programming language?", "a": "guido van rossum"},
    {"q": "What is the square root of 64?", "a": "8"}
]

score = 0

for i, ques in enumerate(questions, start=1):
    print(f"\nQ{i}: {ques['q']}")
    ans = input("Your answer: ").strip().lower()

    if ans == ques["a"]:
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is: {ques['a']}")

# Final result
print("\n🎉 Quiz Completed!")
print(f"Your score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.2f}%")

if percentage == 100:
    print("🏆 Excellent! Perfect score!")
elif percentage >= 60:
    print("👍 Good job! You passed.")
else:
    print("📘 Keep practicing! You can do better next time.")
