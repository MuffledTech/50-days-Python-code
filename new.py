import random

# a list of python tips and examples
python_tips = [
    "📌 **Lists (arrays in Python):**\nmy_list = [1, 2, 3]\nprint(my_list[0])  # prints first item",
    
    "📌 **For Loop:**\nfor i in range(5):\n    print(i)  # prints 0 to 4",
    
    "📌 **Function (def):**\ndef greet(name):\n    print('Hello', name)\n\ngreet('Suresh')",
    
    "📌 **Class:**\nclass Person:\n    def __init__(self, name):\n        self.name = name\n\np = Person('Ram')\nprint(p.name)",
    
    "📌 **New Library (random):**\nimport random\nprint(random.randint(1,10))  # prints random number",
    
    "📌 **New Library (math):**\nimport math\nprint(math.sqrt(16))  # prints 4.0",
    
    "📌 **While Loop:**\ncount = 0\nwhile count < 3:\n    print('Hi')\n    count += 1",
]

print("✨ Learn something new about Python!")
print("-----------------------------------")

# pick a random tip
tip = random.choice(python_tips)
print(tip)
