with open("sample.txt") as f:
    data = f.read()
digits = sum(1 for c in data if c.isdigit())
special = sum(1 for c in data if not c.isalnum() and not c.isspace())
print("Digits             =", digits)
print("Special characters =", special)
