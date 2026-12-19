class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, emp_str):
        name, salary = emp_str.split('-')
        return cls(name, int(salary))

    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

# Example usage
emp_str = "Bob-60000"
emp2 = Employee.from_string(emp_str)
emp2.display()  # Output: Name: Bob, Salary: 60000

