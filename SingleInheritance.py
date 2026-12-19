class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

    def __init__(self, name):
        super().__init__(name)  # Call the constructor of the parent class

d = Dog("Buddy")
d.speak()  # Output: Dog barks

a = Animal("Generic Animal")
a.speak()  # Output: Animal speaks