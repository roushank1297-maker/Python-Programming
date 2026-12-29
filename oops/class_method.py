class Employee:
    no_of_leaves = 8
    def __init__(self, name, salary, role):
        self.name = name 
        self.salary = salary
        self.role = role
    def printdetails(self):
        return f"The Name is (self.name), salary is (self.salary) and role is (self.role)"
    
    #classmethod
    def change_leaves(cls, newleaves):
        cls.no_of_leaves = newleaves

    #classmethod
    def from_str(cls, string):
        params = string.split("-")
        print(params)
        return cls(params[0], params[1], params[2])
        return cls(*string.split("-"))

roshu = Employee("Roshu", 255, "Instructor")
rohan = Employee("Rohan", 455, "Student")
karan = Employee.from_str("Karan-400-student")

print(karan.salary)
rohan.change_leaves(34)
print(roshu.no_of_leaves)