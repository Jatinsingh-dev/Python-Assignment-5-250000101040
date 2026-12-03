word = input("Enter word to search: ").lower()

with open("data.txt", "r") as f:
    for line in f:
        words = [w.strip(".,!?;:\"'()") for w in line.lower().split()]
        if word in words:
            print(line, end="")
