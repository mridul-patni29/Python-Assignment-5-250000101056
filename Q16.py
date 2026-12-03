with open("demo.txt", "w") as f:
    f.write("Original content\n")
with open("demo.txt", "a") as f:
    f.write("Appended content\n")
print("After append mode:")
print(open("demo.txt").read())
with open("demo.txt", "w") as f:
    f.write("New content (old data erased)\n")
print("After write mode:")
print(open("demo.txt").read())
