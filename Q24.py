with open("rplus.txt", "w") as f:
    f.write("Hello Python")
with open("rplus.txt", "r+") as f:
    print("Read   :", f.read())
    f.seek(0)
    f.write("HELLO")
    f.seek(0)
    print("Updated:", f.read())
