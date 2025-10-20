#Polymorphism - Greek word that means to have 'many forms or faces'
#               poly - many
#               morph - form
#               TWO WAYS TO ACHIEVE POLYMORPHISM
#               1. Inheritance = An object could be treated of the same type as its parent class.
#               2. Duck Typing = object must have neccessary attributes/methods to be used for a specific purpose.

from abc import ABC, abstractmethod

class Shape(ABC):#parent class
        @abstractmethod
        def area(self):
                pass
class Circle(Shape):#child class 1 
        def __init__(self,radius):
                self.radius = radius
        def area(self):
                print(f'Circle area: {3.14 * self.radius**2}')
class Square(Shape):#child class 2
        def __init__(self,width):
                self.width = width
        def area(self):
                print(f'Square area: {self.width**2}')
class Triangle(Shape):#child class 3
        def __init__(self,width,height):
                self.width = width
                self.height = height
        def area(self):
                print(f'Triangle area: {self.width * self.height / 2}')

class Pizza(Circle):#child class 4 (not a shape but has area method because it inherited from the circle)
        def __init__(self,topping,radius):
                super().__init__(radius)
                self.topping = topping
#it is inheriting from circle class so we dont need to define area method again
                


shapes = [Circle(4),Square(5),Triangle(6,7),Pizza('pepperoni', 15)]#list of different objects

for shape in shapes:
        shape.area()
        #we are able to call the area method on each object in the list because they all have the area method
        #this is polymorphism in action - we are treating different objects in the same way because they have the same method