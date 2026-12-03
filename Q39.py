with open("sample.txt") as src:
    data = src.read()
with open("reversed.txt", "w") as dst:
    dst.write(data[::-1])
print(open("reversed.txt").read())
