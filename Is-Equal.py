"""
Mutable objects like lists, sets, and dictionaries are stored in different
memory locations even if they have the same values. Therefore, when comparing
mutable objects using 'is', it will return False unless they reference the
same object in memory.
"""

a= 1,2,3,4
b= 1,2,3,4

print(a==b)  #value comparison.   #true because both a and b have the same values.
print(a is b)  #identity comparison or location comparison   #true because both a and b are pointing to the same object in memory.

c= [1,2,3,4]
d= [1,2,3,4]
print(c==d)  #value comparison.  #true because both c and d have the same values.
print(c is d)  #identity comparison or location comparison.  #Printing False because c and d are two different objects in memory.

