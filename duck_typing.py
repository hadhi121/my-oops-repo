#Duck typing - Another way to achieve polymorphism in Python is through duck typing.
#             Object must have the minimum neccessary methods/attributes.
#            "If it looks like a duck and quacks like a duck, it must be a duck."
class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Car:
    alive = False
    def speak(self):
        print("Beep Beep!")

animals = [Dog(),Cat(),Car()]#list of different objects

for animal in animals: 
    animal.speak()#we are able to call the speak method on each object in the list because they both have the speak method
    print(animal.alive) 
