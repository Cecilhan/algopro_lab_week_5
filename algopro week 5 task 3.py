import math

class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height

c = Circle(5)
r = Rectangle(4, 6)
print("Circle area:", c.area())
print("Rectangle area:", r.area())

#1. It uses polymorphism through method overriding, where each subclass provides its own version of the area() method from the Shape class.
#2. Because it avoids code repetition and keeps a consistent structure for all shapes.
#3. class Triangle(Shape):
    #def __init__(self, base, height):
    #   self.base, self.height = base, height

    #def area(self):
    #   return 0.5 * self.base * self.height
