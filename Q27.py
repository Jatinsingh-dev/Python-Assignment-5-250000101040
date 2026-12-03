with open("data.txt", "r") as f:
    print("Position:", f.tell())
    f.read(5)
    print("Position:", f.tell())