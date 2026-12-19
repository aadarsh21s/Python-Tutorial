class Vector:
    def __init__(self, j, k, l):
        self.j = j
        self.k = k
        self.l = l

    def __str__(self):
        return f"{self.j}i, {self.k}j, {self.l}k"

    def __add__(self, x):
        return Vector(self.j + x.j, self.k + x.k, self.l + x.l)

    def __sub__(self, x):
        return Vector(self.j - x.j, self.k - x.k, self.l - x.l)

    def __mul__(self, x):
        return Vector(self.j * x, self.k * x, self.l * x)
    
v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)
print("Vector addition:", v1 + v2)
print("Vector subtraction:", v1 - v2)
print("Vector multiplication:", v1 * 3)