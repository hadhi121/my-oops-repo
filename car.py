class Car:
    def __init__(self,model,year,color,for_sale):
        self.model = model 
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f'You drive the {self.color} {self.model}')#self refer to the object we currently using

    def stop(self):
        print(f'You stop the {self.color} {self.model}')

#from car import Car (from car.py import the Car class)


car1 = Car('Mustang',2024,'red',False)  
car2 = Car('Corvette',2025,'blue',True)
car3 = Car('Charger',2026,'yellow',True)


print(car1.model)   # Output: Mustang
print(car2.model)   # Output: Corvette
print(car3.model)   # Output: Charger

car1.drive()  # Output: You drive the car
car1.stop()   # Output: You stop the car


