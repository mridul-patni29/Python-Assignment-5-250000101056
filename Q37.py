ch = "P"
with open("sample.txt") as f:
    for line in f:
        if line.startswith(ch):
            print(line, end="")
