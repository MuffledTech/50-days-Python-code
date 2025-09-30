# Define a class
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def show_info(self):
        print(f"This car is a {self.color} {self.brand}.")

# Create objects from the class
car1 = Car("Toyota", "Red")
car2 = Car("Tesla", "Black")

# Call methods using objects
car1.show_info()
car2.show_info()
