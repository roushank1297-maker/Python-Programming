class Employee:
    no_of_leaves = 0
    def printdetails(self):
        return f"Name is {self.name}.salary is {self.salary} and role is {self.role}"
    
roshu = Employee()
rohan = Employee()

roshu.name = "Roshu"
roshu.salary = 500
roshu.role = "Instructor"

rohan.name = "Rohan"
rohan.salary = 600
rohan.role = "Student"
print(roshu.printdetails())




# Second example
class person:
    def __init__(self, n, o):
        print("Hey I am a person")
        self.name = n
        self.occ = o
    # name = "Roshu"
    # occ = "Developer"

    def info(self):
        print(f"{self.name} is a {self.occ}")

a = person("Roshu", "Developer")
b = person("Rahul", "HR")

a.info()
b.info()

# print(a.name)
# a.name = "Rahul"
# a.occ = "HR"
# a.info()