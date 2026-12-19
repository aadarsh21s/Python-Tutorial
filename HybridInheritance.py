class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(f"Name: {self.name}")

class Student(Person):
    def study(self):
        print(f"{self.name} is studying.")

class Worker(Person):
    def work(self):
        print(f"{self.name} is working.")

class Intern(Student, Worker):
    def role(self):
        print(f"{self.name} is an intern.")

i = Intern("Alice")
i.show_name()
i.study()
i.work()
i.role()