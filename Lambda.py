#This is a simple example of using a lambda function in Python. A lambda function is an anonymous function that can take any number of arguments but can only have one expression. In this example, we define a lambda function that doubles the input value.
# def double(x):
#     return x * 2

#The above function can be rewritten as a lambda function as follows:
double = lambda x: x * 2
cube = lambda x: x ** 3
avg = lambda x, y, z: (x + y + z) / 3
print(double(5))  # Output: 10
print(cube(5))    # Output: 125
print(avg(5, 10, 15))  # Output: 10.0 


#This is another example of using a lambda function as an argument to another function. In this example, we define a function called app that takes a function and a value as arguments. The app function adds 6 to the result of calling the passed-in function with the given value.
def app(fx, value):
    return 6 + fx(value)

print(app(double, 5))  # Output: 16
print(app(lambda x: x * x * x, 2))  # Output: 14
