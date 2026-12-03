with open("sample.txt", "r") as f:
    print("Position:", f.tell())
    f.seek(8)
    print("After seek(8):", f.tell())
    print("Next 6 chars :", f.read(6))
    f.seek(0)
    print("After seek(0):", f.tell(), "->", f.read(7))
