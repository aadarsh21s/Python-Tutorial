with open("Python-Tutorial/File/sample.txt", "w") as f:
    f.write("Hello, World!")
    f.truncate(5)  # Truncate the file to 5 bytes

with open("Python-Tutorial/File/sample.txt", "r") as f:
    content = f.read()
    print(content)  # Output: Hello