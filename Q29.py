pos = 15
with open("sample.txt", "r") as f:
    f.seek(pos)
    print(f"Reading from position {pos}:")
    print(f.read(30))
