with open("data.txt", "r") as f:
    words = f.read().split()
    print("Total words:", len(words))
