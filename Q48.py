import os
p = "sample.txt"
if os.path.exists(p):
    print(p, "exists")
    print("Size =", os.path.getsize(p), "bytes")
else:
    print(p, "does not exist")
