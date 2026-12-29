# classes - Template
# object - Instance of the class
# DRY - Do not repeat yourself

class student:
    pass
roshu = student()
golu = student()
roshu.name = "Roshu"
roshu.std = 12
roshu.section = 1
golu.std = 10
golu.subjects = ["hindi", "physics"]
print(roshu.section, golu.subjects)



# Second example
class person:
    name = "Roushan"
    occupation = "Software Developer"
    network = 100
    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = person()
b = person()
c = person()
a.name = "Roshu"     # change name
a.occupation = "Accountant"    # change occupation

b.name = "Ravi"
b.occupation = "HR"

# print(a.name, a.occupation)
a.info()
b.info()
c.info()