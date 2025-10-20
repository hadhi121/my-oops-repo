#Class methods = Allows operations related to class itself.
#               Take (cls) as the first parameter , which represents the class itself.

class Student:
    count = 0
    total_gpa = 0
    def __init__(self,name,gpa):
        self.name = name
        self.gpa = gpa
        Student.count  += 1
        Student.total_gpa += gpa

    #instance method
    def get_info(self):
        return f'{self.name} {self.gpa}'
    
    @classmethod
    def get_count(cls):
        return f'Total # of students : {cls.count}'
    
    @classmethod
    def get_avg_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f'Average gpa : {cls.total_gpa/cls.count:.2f}'

    
std1 = Student('Spongebob',3.2)
std1 = Student('Patrick',2.0)
std1 = Student('Sandy',4.0)


print(Student.get_count())
print(Student.get_avg_gpa())

