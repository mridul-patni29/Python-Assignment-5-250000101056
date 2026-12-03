with open("sample.txt") as src, open("upper.txt", "w") as dst:
    dst.write(src.read().upper())
print(open("upper.txt").read())
