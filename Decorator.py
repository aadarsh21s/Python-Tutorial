# def greet(fx):
#     def wrapper(*args, **kwargs):
#         print("Hello!")
#         fx(*args, **kwargs)          #*args and **kwargs are used to pass a variable number of arguments to the function fx
#         print("Goodbye!")
#     return wrapper

# @greet
# def say_name(name):
#     print(f"My name is {name}")

# def add(a,b):
#     print(a+b)

# say_name("Alice")          #simple decorator usage, by using @greet, we are decorating the say_name function with the greet decorator.
# greet(add)(3, 4)     #This will greet and then call the add function with arguments 3 and 4.     #No @greet decorator is used here, instead we are calling the greet function directly and passing the add function as an argument to it. This will return the wrapper function which will then be called with the arguments 3 and 4.


#logging decorator
import logging

def log_function_call(func):
    def wrapper(*args, **kwargs):
        logging.info(f"Calling function {func.__name__} with arguments: {args} and keyword arguments: {kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Function {func.__name__} returned: {result}")
        return result
    return wrapper

@log_function_call
def multiply(a, b):
    return a * b






