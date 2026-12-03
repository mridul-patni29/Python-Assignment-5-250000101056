with open("aplus.txt", "w") as f:
    f.write("Existing line\n")
with open("aplus.txt", "a+") as f:
    f.write("Appended line\n")
    f.seek(0)
    print(f.read())
