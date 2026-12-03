word = "simple"
with open("sample.txt") as f:
    data = f.read()
if word in data:
    print("The word", repr(word), "exists in the file")
else:
    print("The word", repr(word), "does not exist in the file")
