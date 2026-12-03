names = ["Amit", "Riya", "Karan", "Neha", "Rahul"]
with open("students.txt", "w") as f:
    for n in names:
        f.write(n + "\n")
with open("students.txt") as f:
    print(f.read())
