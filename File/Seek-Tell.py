## Python program to demonstrate the use of seek() and tell() methods
with open("Python-Tutorial/File/myFile.txt", "r") as f:
    print(type(f))
#Move the cursor to the 10th byte in the file. #Seek() method is used to move the cursor to a specific position in the file. The first argument is the offset (in bytes) from the beginning of the file, and the second argument is the reference point (0 for beginning of file, 1 for current position, and 2 for end of file).
    f.seek(10)

    #tell() method returns the current position of the cursor in the file
    print(f"Current position of the cursor: {f.tell()}")

    data = f.read(5)
    print(f"Data read from file: {data}")