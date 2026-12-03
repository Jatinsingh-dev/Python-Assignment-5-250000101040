with open("data.txt", "r") as f:
    f.seek(5)
    print("Position:", f.tell())