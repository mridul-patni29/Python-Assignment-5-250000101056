text = input("Enter text to store in file: ")
with open("userdata.txt", "w") as f:
    f.write(text)
print("Saved. File contains:")
with open("userdata.txt") as f:
    print(f.read())
