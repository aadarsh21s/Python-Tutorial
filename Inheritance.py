class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee Name is : {self.name}, And his/her Salary is : {self.salary}")

class Programmer(Employee):
    def showLanguage(self, language):
        print(f"Employee Name is : {self.name}, And his/her Salary is : {self.salary}, And he/she knows {language}")

e1 = Employee("John", 50000)
e1.display()

e2 = Programmer("Alice", 70000)
e2.display()
e2.showLanguage("Python")

