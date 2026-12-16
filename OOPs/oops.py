# OOPS IN PYTHON - PRACTICAL REVISION
# Class, object, constructor, self, attributes and methods.

import math


print("========== 1. CLASS AND OBJECT ==========")

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Rutvi", 20)
student2 = Student("Poojan", 15)

student1.display()
student2.display()


print("\n========== 2. POINT CLASS ==========")

class Point:
    def __init__(self, a=0, b=0):
        # self refers to the current object.
        # self is not a keyword; it is the usual naming convention.
        self.x = a
        self.y = b

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def distance_between_points(self, p2):
        return math.sqrt((p2.x - self.x) ** 2 + (p2.y - self.y) ** 2)

    def mid_point(self, p4):
        return ((self.x + p4.x) / 2, (self.y + p4.y) / 2)


p = Point(3, 4)
print("Point coordinates:", p.x, p.y)
print("Distance from origin:", p.distance_from_origin())

p1 = Point(7, 8)
p2 = Point(12, 14)
print("Distance between points:", p1.distance_between_points(p2))

p3 = Point(1, 2)
p4 = Point(2, 1)
print("Midpoint:", p3.mid_point(p4))


print("\n========== 3. DEFAULT CONSTRUCTOR VALUES ==========")

p5 = Point()
print("Default point:", p5.x, p5.y)

p6 = Point(5)
print("Point with one coordinate:", p6.x, p6.y)


print("\n========== 4. OBJECT ATTRIBUTES ==========")

class Car:
    def __init__(self, brand, colour):
        self.brand = brand
        self.colour = colour

    def display(self):
        print("Brand:", self.brand)
        print("Colour:", self.colour)


car1 = Car("Toyota", "White")
car2 = Car("Honda", "Black")

car1.display()
car2.display()


print("\n========== OOPS REVISION COMPLETED ==========")
