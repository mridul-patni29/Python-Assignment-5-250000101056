with open("sample.txt") as f:
    words = f.read().split()
longest = max(words, key=len)
print("Longest word:", longest, "(length", len(longest), ")")
