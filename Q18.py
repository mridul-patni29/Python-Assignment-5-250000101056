students = [("Amit", 101, 88), ("Riya", 102, 92), ("Karan", 103, 75)]
with open("details.txt", "w") as f:
    for name, roll, marks in students:
        f.write(f"Name: {name}, Roll No: {roll}, Marks: {marks}\n")
print(open("details.txt").read())
