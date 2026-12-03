word = "python"
with open("sample.txt") as f:
    data = f.read().lower()
print("Occurrences of", repr(word), "=", data.count(word))
