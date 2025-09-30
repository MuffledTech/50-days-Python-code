import random

# Define parts of the face
eyes = ['^', 'o', '-', '*', 'O']
mouths = ['_', '.', 'o', 'v', 'w']

# Randomly pick eye and mouth
left_eye = random.choice(eyes)
right_eye = random.choice(eyes)
mouth = random.choice(mouths)

# Build the face
face = f"{left_eye}{mouth}{right_eye}"

print("Your random emoji face is: " + face)
