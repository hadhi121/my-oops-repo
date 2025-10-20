#Property Decorator used to define a method as a property(it can accessed like an attribute)
#           Benefit: Add additional logic when read , write or delete attributes
#            Gives you getter , setter and deleter method

class Rectangle:
    def __init__(self,width,height):
        self._width = width# these attributes they're meant to be protected
        self._height = height

    @property
    def width(self):
        return f'{self._width:.1f}cm'

    @property
    def height(self):
       return f'{self._height:.1f}cm'

    @width.setter
    def width(self,new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print('width must be > 0')

    @height.setter
    def height(self,new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print('height must be > 0')

    @width.deleter #deleter method
    def width(self):
        del self._width
        print('width has been deleted')#just to confirm

    @height.deleter #deleter method
    def height(self):
        del self._height
        print('height has been deleted')#just to confirm

rectangle = Rectangle(3,4)

rectangle.width = 5 #to write or change attributes(setter)
rectangle.height = 6

print(rectangle.width)# Getter(to read)
print(rectangle.height)

del rectangle.width
del rectangle.height