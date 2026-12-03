import os
name = "sample.txt"
print("File name     :", name)
print("Base name     :", os.path.basename(name))
print("Size (bytes)  :", os.path.getsize(name))
print("Extension     :", os.path.splitext(name)[1])
info = os.stat(name)
print("Size via stat :", info.st_size)
print("Is a file     :", os.path.isfile(name))
