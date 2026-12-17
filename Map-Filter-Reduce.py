def cube(x):
    return x ** 3


numbers = [1, 2, 3, 4, 5]
#Using a for loop to apply the cube function to each item in the numbers list and store the results in a new list called num.
# num = []
# for item in numbers:
#     num.append(cube(item))

#Using the map function to apply the cube function to each item in the numbers list and store the results in a new list called new.
new = list(map(cube, numbers))
print(new)  # Output: [1, 8, 27, 64, 125]

#Using a lambda function with the map function to achieve the same result as above.
new_lambda = list(map(lambda x: x ** 3, numbers))
print(new_lambda)  # Output: [1, 8, 27, 64, 125]

#Using the map function with multiple iterables. In this example, we will use two lists and a lambda function to add corresponding elements from both lists.
list1 = [1, 2, 3]
list2 = [4, 5, 6]
#Using the map function to add corresponding elements from list1 and list2.
result = list(map(lambda x, y: x + y, list1, list2))
print(result)  # Output: [5, 7, 9]


#Filtering elements from a list using the filter function. In this example, we will filter out even numbers from a list.
numbers = [1, 2, 3, 4, 5, 6]
#Using the filter function to filter out even numbers from the numbers list.
filtered_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(filtered_numbers)  # Output: [1, 3, 5]

#similarly, we can use a named function instead of a lambda function to filter elements from a list. In this example, we will filter out numbers greater than 4 from the numbers list.
def filt(a):
    return a>4

new = list(filter(filt, numbers))
print(new)  # Output: [5, 6]

#reducing a list to a single value using the reduce function from the functools module. In this example, we will use the reduce function to calculate the product of all elements in a list.
from functools import reduce
numbers = [1, 2, 3, 4, 5]
#Using the reduce function to calculate the product of all elements in the numbers list.
product = reduce(lambda x, y: x * y, numbers)
print(product)  # Output: 120

#Using a named function instead of a lambda function to calculate the sum of all elements in a list using the reduce function.
def add(x, y):
    return x + y

sum = reduce(add, numbers)
print(sum)  # Output: 15