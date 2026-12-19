class Employee:
    def __init__(self, name):
        self.name = name
class Dancer:
    def __init__(self, style):
        self.style = style

class DancingEmployee(Employee, Dancer):
    def __init__(self, name, style):
        Employee.__init__(self, name)  # Call the constructor of Employee
        Dancer.__init__(self, style)   # Call the constructor of Dancer

    def __str__(self):
        return super().__str__()

    def display_info(self):
        print(f"Name: {self.name}, Dance Style: {self.style}")

# Create an instance of DancingEmployee
dancing_employee = DancingEmployee("Alice", "Ballet")
print(dancing_employee)
dancing_employee.display_info()