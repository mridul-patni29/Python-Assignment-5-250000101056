with open("sample.txt", "r") as f:
    data = f.read()
print("Total words =", len(data.split()))
