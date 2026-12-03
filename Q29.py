pos = int(input("Enter position: "))
with open("data.txt", "r") as f:
    f.seek(pos)          # reliable for plain English (ASCII) text
    print(f.read())