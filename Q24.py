with open("data.txt", "r+") as f:
    print(f.read())
    f.write("\nAdded using r+")