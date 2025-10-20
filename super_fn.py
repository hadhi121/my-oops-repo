#super() = function used in a child class to call a method from the parent class(superclass)
#         Allows you to extend the functionality of the inherited method

class Shape:#parent class
    def __init__(self,color,is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f'it is {self.color} in color and {"filled" if self.is_filled else "not filled"}')
class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius =radius
    def describe(self):
        print(f'it is a circle with an area of {3.14 * self.radius**2}cm^2')
        super().describe()#calls the describe method from the parent class
           
class Square(Shape):
    def __init__(self,color,is_filled,width):
        super().__init__(color,is_filled)
        self.width = width
        def describe(self):
           print(f'it is a square with an area of {self.width**2}cm^2')
           super().describe()


class Triangle(Shape):
    def __init__(self,color,is_filled,width,height):
        super().__init__(color,is_filled)
        self.width = width
        self.height = height
        def describe(self):
           print(f'it is a triangle with an area of { self.width * self.height/2}cm^2')
           super().describe()


circle = Circle("Red",True,radius = 5)
square = Square("Blue",False,width = 4)#height is not added because square has all sides equal
triangle = Triangle("Green",True,width = 3,height = 6)



circle.describe()