with open("sample.txt", "r") as src, open("copy.txt", "w") as dst:
    dst.write(src.read())
print("File copied. Contents of copy.txt:")
print(open("copy.txt").read())
