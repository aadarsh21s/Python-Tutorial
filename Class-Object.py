class Person:
    name = "Unik"
    occupation = "Engineer"
    salary = 50000

    def info(self):
        print(f"{self.name} is an {self.occupation} earning ${self.salary} per year.")

a = Person()
a.info()

b = Person()
b.name = "Alice"
b.occupation = "Doctor"
b.salary = 120000
b.info()