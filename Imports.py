# #This is a simple example of importing the math module in Python and using its sqrt function to calculate the square root of 16.
# import math
# print(math.sqrt(16))  # Output: 4.0

# #This is another example of importing specific functions from the math module in Python and using them to calculate the square root of 25 and multiply it by pi.
# from math import sqrt,pi
# result = sqrt(25) * pi
# print(result)  # Output: 15.707963267948966 

# #This is an example of importing the math module with an alias 'm' and using its sqrt function to calculate the square root of 36 and multiply it by pi.
# import math as m
# result = m.sqrt(36) * m.pi
# print(result)  # Output: 18.84955592153876

# #This is an example of importing specific functions from the math module with aliases and using them to calculate the square root of 49 and multiply it by pi.
# from math import sqrt as s, pi as p
# result = s(49) * p
# print(result)  # Output: 21.991148575128552 

# #This is an example of importing all functions from the math module using the wildcard '*' and using the sqrt function to calculate the square root of 64 and multiply it by pi.
# from math import *
# result = sqrt(64) * pi
# print(result)  # Output: 25.132741228718345

#This is an example of using the dir() function to list all the attributes and methods of the math module, and also checking the type of math.nan.
import math
print(dir(math))  # Output: List of all attributes and methods of the math module
print(math.nan, type(math.nan))  # Output: nan <class 'float'>

# #This is an example of importing a custom module named 'Eg_For_Imports' and calling its 'Welcome' function to print a welcome message.
# import Eg_For_Imports
# Eg_For_Imports.Welcome()
# print(Eg_For_Imports)