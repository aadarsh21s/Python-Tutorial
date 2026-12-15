#This is a simple program to read a file line by line in Python.
# f = open("Python-Tutorial/File/myFile.txt", "r")
# while True:
#     line = f.readline()
#     if not line:
#         break
#     print(line.strip())
# f.close()

#This is a simple program to read a file line by line in Python using with statement.
f = open("Python-Tutorial/File/Marks.txt", "r")
i = 0
while True:
    i+=1 
    line = f.readline()
    if not line:    
        break
    m1 = int(line.split(",")[0])
    m2 = int(line.split(",")[1])
    m3 = int(line.split(",")[2])
    print(f"Marks of student {i} in subject 1 is {m1}")
    print(f"Marks of student {i} in subject 2 is {m2}")
    print(f"Marks of student {i} in subject 3 is {m3}")

    print(f"Total marks of student {i} is {m1+m2+m3}")

#For Writelines 
# f = open("Python-Tutorial/File/Marks.txt", "w")
# marks = ["90,80,70\n", "85,75,65\n", "95,85,75\n", "88,78,68\n"]
# f.writelines(marks)
# f.close()