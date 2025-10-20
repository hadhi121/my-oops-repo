# Nested classes = A class within another class
'''               class outer:
                    class inner: '''

'''Benefits : Allows you to logically group classes that are closely related
              Encapsulates private details that aren't relevant outside of the outer class
              keeps the namespace clean; reduces the possibility of naming conflicts'''
class Company:
    class Employee:
        def __init__(self,name,position):
            self.name = name
            self.position = position

        def get_details(self):
            return f'{self.name}  {self.position}'

    def __init__(self,company_name):
        self.company_name = company_name
        self.employees = []

    def add_employee(self,name,position):
        new_employee = self.Employee(name , position)#when we receive a name and position we will pass that to employee constructor
        self.employees.append(new_employee)

    def list_employees(self):
        return [f'{x.get_details()}'for x in self.employees]

company1 = Company('Krusty Krab')
company1.add_employee('Eugene','Manager')
company1.add_employee('Spongebob','Cook')
company1.add_employee('Squidward','Cashier')

company2 = Company('AS Innovations pvt ltd')
company2.add_employee('Abdul hadhi','CEO')
company2.add_employee('Hadhi','HR')

for x in company2.list_employees():
    print(x)

