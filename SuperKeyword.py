class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Programmer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language


# Example usage
a = Programmer("Alice", 70000, "Python")
b = Employee("Bob", 60000)
print(f"Programmer: {a.name}, Salary: {a.salary}, Language: {a.language}")
print(f"Employee: {b.name}, Salary: {b.salary}")
