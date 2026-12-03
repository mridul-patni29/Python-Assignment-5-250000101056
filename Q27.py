with open("sample.txt", "r") as f:
    print("Initial position:", f.tell())
    f.read(10)
    print("After reading 10 characters:", f.tell())
    f.readline()
    print("After reading rest of line  :", f.tell())
