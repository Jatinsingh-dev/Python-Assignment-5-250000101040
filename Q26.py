with open("data.txt", "a+") as f:
    f.write("\nAdded using a+")
    f.seek(0)
    print(f.read())