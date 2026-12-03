import os
with open("old_name.txt", "w") as f:
    f.write("Some data")
print("Before rename:", os.path.exists("old_name.txt"), os.path.exists("new_name.txt"))
os.rename("old_name.txt", "new_name.txt")
print("After rename :", os.path.exists("old_name.txt"), os.path.exists("new_name.txt"))
