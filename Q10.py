with open("data.txt", "r") as f:
    lines = f.readlines()

for line in reversed(lines):
    print(line.rstrip("\n"))
