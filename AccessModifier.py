# #Public access modifier
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary 

# a=Employee("John", 50000)
# print(a.name)
# print(a.salary)

# #Private access modifier
# class Employee:
#     def __init__(self, name, salary):
#         self.__name = name
#         self.__salary = salary

# a=Employee("John", 50000)
# # print(a.__name) # This will raise an AttributeError
# print(a._Employee__name) # This will print "John"


##protected access modifier simple example
# class Student:
#     def __init__(self, name, age):
#         self._name = name  # Protected attribute
#         self._age = age    # Protected attribute

# student1 = Student("Alice", 20)
# print(student1._name)  # Accessing protected attribute (not recommended)
# print(student1._age)   # Accessing protected attribute (not recommended)

##example of protected access modifier with inheritance
class Student:
    def __init__(self):
        self._name = "John"  

    def _fullName(self):        # Protected method
        return "John Doe"

class College(Student):
    def display(self):
        print(f"Student Name is : {self._name}, And his/her Full Name is : {self._fullName()}")

obj1 = Student()
print(obj1._name)  # Accessing protected attribute (not recommended)
print(obj1._fullName())  # Accessing protected method (not recommended)
obj = College()
obj.display()  # Accessing protected attributes and methods from the subclass




