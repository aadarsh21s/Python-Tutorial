class Employee:
    def __init__(self, name):
        self.name = name

    def __len__(self):
        i=0
        for char in self.name:
            i+=1
        return i

    def __str__(self):
        return f"Employee Name: {self.name}"

    def __repr__(self):
        return f"Employee('{self.name}')"

    def __call__(self):
        return f"Employee '{self.name}' is called as a function."

# e=Employee("John Doe")  
# print(e.name)
# print(len(e))  # Output: 8
