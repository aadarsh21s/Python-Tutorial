class Math:
    def __init__(self, value):
        self.value = value
    def addtonum(self, n):
        return self.value + n
    @staticmethod
    def add(x, y):
        return x + y

a=Math(10)
print(a.addtonum(5))  # Output: 15  #As we can see, we can call the instance method using the instance of the class.
print(Math.add(3, 4))  # Output: 7  #As we can see, we can call the static method using the class name or an instance of the class.
print(a.add(3, 4))  # Output: 7    #As we can see, we can call the static method using the class name or an instance of the class.

