class Employee:
    pass
roshu = Employee()
rohan = Employee()

roshu.name = "Roshu"
roshu.salary = 500
roshu.role = "Instructor"

rohan.name = "Rohan"
rohan.salary = 600
rohan.role = "Student"
# print(roshu.salary, rohan.name)
print(Employee.no_of_leaves)
print(rohan.__dict__)
rohan.no_of_leaves = 9
print(Employee.no_of_leaves)



# Second example
class Employee:
    companyName = "Apple"
    noOfEmployees = 0

    def __init__(self, name):
        self.name = name
        self.raise_amount = 0.02

    def showDetails(self):
        print(f"The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")

emp1 = Employee("Roushan")
emp1.raise_amount = 0.3
emp1.companyName = "Apple India"
emp1.showDetails()

emp2 = Employee("Rohan")
emp2.companyName = "Nestle"
emp2.showDetails()