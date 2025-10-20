# Aggregation = 'has a' relationship
#Composition = 'owns - a' relationship.composed object(our car) directly owns its components(our engine and wheels),
#               which cannot exist independently.

class Engine:
    def __init__(self,horse_power):
        self.horse_power = horse_power

class Wheel:
    def __init__(self,size):
        self.size = size

class Car:
    def __init__(self,make,model,horse_power,wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(horse_power) #here is composition.we pass one argument hp to engine constructor
        self.wheels = [Wheel(wheel_size) for wheel in range(4)] #this will create 4 wheel objects for us
        #this is composition coz we're creating engine and wheel objects inside this class car
        #class car owns an engine and 4 wheels

    def display_car(self):
        print( f"{self.make} {self.model} {self.engine.horse_power}(hp) {self.wheels[0].size}")

car1 = Car('Ford ','Mustang',500 ,wheel_size = 18)
car2 = Car('Chevrolet ','Corvette',670 ,wheel_size = 19)

print(car1.display_car())
print(car2.display_car())


        