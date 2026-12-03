with open("wplus.txt", "w+") as f:
    f.write("Hello w+")
    f.seek(0)
    print(f.read())