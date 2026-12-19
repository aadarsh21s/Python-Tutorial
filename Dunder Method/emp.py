from init_len_str_repr_call import Employee

e=Employee("John Doe")
print(e)
print(len(e))  # Output: 8
print(str(e))  # Output: Employee Name: John Doe
print(repr(e))  # Output: Employee('John Doe')
print(e())  # Output: Employee 'John Doe' is called as a function.