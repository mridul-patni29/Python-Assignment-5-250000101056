f = open("sample.txt", "r")
print("Is file closed?", f.closed)
f.close()
print("Is file closed?", f.closed)
try:
    f.read()
except ValueError as e:
    print("Error:", e)
