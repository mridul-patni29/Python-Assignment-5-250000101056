with open("file1.txt") as a, open("file2.txt") as b:
    merged = a.read() + b.read()
with open("merged.txt", "w") as m:
    m.write(merged)
print("Merged file contents:")
print(open("merged.txt").read())
