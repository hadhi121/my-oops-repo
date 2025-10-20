#Abstract Classes:A class that cannot be instantiated on its own;meant to be subclassed.
#                 It can contain abstract methods,which are declared but have no definition.
#                 Abstract classes are defined using the abc module and the ABC class as a base class.
#                 Abstract classes benefits:
#                 1.Prevents instantiation of the class itself.
#                 2.Requires children to use inherited abstract methods.

from abc import ABC, abstractmethod

class Vehicle(ABC):#abstract class
    @abstractmethod
    def go(self):#not defining just declaring
        pass

    @abstractmethod
    def stop(self):
        pass
#vehicle = Vehicle() (cannot instantiate abstract class)
class Car(Vehicle):#subclass 1
    def go(self):
        print("you drive the car")
    
    def stop(self):
        print("you stop the car")

car = Car()
car.go()
car.stop()
class Motorcycle(Vehicle):#subclass 2
    def go(self):
        print("you ride the motorcycle")
    def stop(self):
        print("you stop the motorcycle")
        
motorcycle = Motorcycle()
motorcycle.go()
motorcycle.stop()

class Boat(Vehicle):#subclass 3
    def go(self):
        print("you sail the boat")
    def stop(self):
        print("you stop the boat")
    
boat = Boat()
boat.go()
boat.stop()