with open("wplus.txt", "w+") as f:
    f.write("Written using w+ mode")
    f.seek(0)
    print("Read back:", f.read())
