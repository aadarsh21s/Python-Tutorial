class Person:
    def __init__(self, name, age):
        print("Constructor called")
        self.name = name
        self.age = age

    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")

a= Person("John", 30)
a.info()
b= Person("Alice", 25)
b.info()