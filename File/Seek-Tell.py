with open("Python-Tutorial/File/myFile.txt", "r") as f:
    print(type(f))

    f.read(10)

    data = f.read(5)
    print(f"Data read from file: {data}")