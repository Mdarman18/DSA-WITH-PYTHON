'''class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

a = Node(1)
print(a)'''
class Car:
    def __init__(self, brand, color):
        self.brand = brand      # data/attribute
        self.color = color

    def drive(self):           # behavior/method
        print(f"The {self.color} {self.brand} is driving.")

# Create an object (instance) of the Car class
my_car = Car("Toyota", "red")

print(my_car.brand)  # Output: Toyota
my_car.drive()       # Output: The red Toyota is driving.

