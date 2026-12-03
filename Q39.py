with open("data.txt") as src, open("reverse.txt", "w") as dst:
    dst.write(src.read()[::-1])