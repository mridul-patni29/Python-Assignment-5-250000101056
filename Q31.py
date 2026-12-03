with open("sample.txt") as f:
    data = f.read()
count = sum(1 for ch in data.lower() if ch in "aeiou")
print("Number of vowels =", count)
