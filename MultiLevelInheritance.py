class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def showDetails(self):
        print(f"The name of animal is: {self.name} and the species is {self.species}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, species="Dog")
        self.breed = breed

    def showDetails(self):
        super().showDetails()
        print(f"Breed: {self.breed}")

class GoldenRetriever(Dog):
    def __init__(self, name, color):
        super().__init__(name, breed="Golden Retriever")
        self.color = color

    def showDetails(self):
        super().showDetails()
        print(f"Color: {self.color}")

o = GoldenRetriever("Tom", "Black")
o.showDetails()
print(GoldenRetriever.mro())          