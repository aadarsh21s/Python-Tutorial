class Myclass:
    def __init__(self, value):
        self._value = value

    def show(self):
        print(self._value)

    @property
    def value(self):
        return 10 * self._value

    @value.setter
    def value(self, new_value):
        self._value = new_value/10

obj = Myclass(10)
obj.value = 20
print(obj.value)
obj.show()