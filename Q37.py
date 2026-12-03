ch = input("Enter starting character: ")
with open("data.txt") as f:
    for line in f:
        if line.startswith(ch):
            print(line, end="")