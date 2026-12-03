import os
with open("temp.txt", "w") as f:
    f.write("temporary file")
print("Exists before delete:", os.path.exists("temp.txt"))
os.remove("temp.txt")
print("Exists after delete :", os.path.exists("temp.txt"))
