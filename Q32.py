with open("sample.txt") as f:
    data = f.read()
up = sum(1 for c in data if c.isupper())
low = sum(1 for c in data if c.islower())
print("Uppercase letters =", up)
print("Lowercase letters =", low)
