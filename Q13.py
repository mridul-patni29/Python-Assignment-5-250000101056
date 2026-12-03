lines = ["First line\n", "Second line\n", "Third line\n"]
with open("lines.txt", "w") as f:
    f.writelines(lines)
with open("lines.txt") as f:
    print(f.read())
