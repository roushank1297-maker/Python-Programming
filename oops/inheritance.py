class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def showDetails(self):
        print(f"The name of Employee: {self.id} is {self.name}")

class programmer(Employee):
    def showLanguage(self):
        print("The default language is python")


e1 = Employee("Rohan Das", 400)
e1.showDetails()
e2 = programmer("Roushan", 4100)
e2.showDetails()