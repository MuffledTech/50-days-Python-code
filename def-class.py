# A simple class to learn how class and def work in Python

# Define a class named Student
class Student:
    # This is called a constructor method, it runs when you create a Student object
    def __init__(self, name, age):
        self.name = name  # store name
        self.age = age    # store age

    # A method to show student details
    def introduce(self):
        print(f"Hi! My name is {self.name} and I am {self.age} years old.")

    # A method to update age
    def birthday(self):
        self.age += 1
        print(f"Happy Birthday {self.name}! You are now {self.age} years old.")

# --------------------------
# Let's try using the class
# --------------------------

# Create a student object
student1 = Student("Suresh", 16)

# Call methods (functions inside a class)
student1.introduce()
student1.birthday()
student1.introduce()
