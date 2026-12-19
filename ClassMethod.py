class Employee:
    CompanyName = "TechCorp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def get_company_name(cls, newCompany):
        cls.CompanyName = newCompany

# Example usage
emp1 = Employee("Alice", 50000)
print(emp1.name)  # Output: Alice
print(emp1.salary)  # Output: 50000
print(Employee.CompanyName)  # Output: TechCorp

# Changing the company name using the class method
Employee.get_company_name("InnovateTech")
print(Employee.CompanyName)  # Output: InnovateTech

emp1.get_company_name("NextGen Solutions")
print(Employee.CompanyName)  # Output: NextGen Solutions