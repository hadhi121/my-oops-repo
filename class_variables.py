#class variables =  shared among all instances of a class
#                  allow you to share data among all instances of a class
#                  defined outside of a constructor ( __init__() method)
#instance variables = unique to each instance, 
# defined inside a constructor ( __init__() method)
class Student:
    num_students = 0 #class variable
    class_year = 2025 #class variable
    def __init__(self, name , age):#constructor
        self.name = name #instance variable
        self.age = age
        Student.num_students += 1 #if we are modifying a class variable inside a method we need to use the class name

student1 = Student('Spongebob',30)
student2 = Student('Patrick',35)
student3 = Student('Squidward',55)
student4 = Student('Sandy',27)

print(Student.num_students)  # we can access class variable using the class name
print(student1.class_year)#  also access class variable using an instance of the class

print(student1.name)    
print(student2.name)
print(student3.name)
print(student4.name)
print(f'My graduating class of {Student.class_year} has {Student.num_students} students')