class Employee:
    Company = "ABC Corp"  # Class variable
    noOfEmployees = 0  # Class variable to keep track of the number of employees
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.noOfEmployees += 1  # Incrementing the class variable

    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Company: {self.Company}")

# Creating instances of the Employee class
emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

# Displaying employee details
emp1.display()  # Output: Name: Alice, Salary: 50000, Company: ABC Corp
emp2.display()  # Output: Name: Bob, Salary: 60000, Company: ABC Corp

print(f"Total employees: {Employee.noOfEmployees}")  # Output: Total employees: 2
