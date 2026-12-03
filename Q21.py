f = open("sample.txt", "r")
print("Mode:", f.mode)
print("First line:", f.readline().strip())
f.close()
