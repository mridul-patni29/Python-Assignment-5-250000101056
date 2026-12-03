with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!\n")
print("File created.")
with open("welcome.txt") as f:
    print("Contents:", f.read())
