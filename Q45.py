import os
if not os.path.exists("my_folder"):
    os.mkdir("my_folder")
    print("Directory 'my_folder' created")
else:
    print("Directory already exists")
print("Is directory:", os.path.isdir("my_folder"))
