import os
os.makedirs("data_dir", exist_ok=True)
for p in ("sample.txt", "data_dir", "nothing_here"):
    if os.path.isfile(p):
        print(p, "-> is a file")
    elif os.path.isdir(p):
        print(p, "-> is a directory")
    else:
        print(p, "-> does not exist")
