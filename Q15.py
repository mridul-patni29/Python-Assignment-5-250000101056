with open("notes.txt", "w") as f:
    f.write("Line 1: original text\n")
with open("notes.txt", "a") as f:
    f.write("Line 2: appended text\n")
with open("notes.txt") as f:
    print(f.read())
