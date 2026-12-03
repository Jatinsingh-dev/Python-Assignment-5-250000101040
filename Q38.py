with open("data.txt") as src, open("upper.txt", "w") as dst:
    dst.write(src.read().upper())