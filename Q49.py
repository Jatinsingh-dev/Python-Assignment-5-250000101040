import os
with open("old.txt", "w") as f:
    f.write("This file will be renamed.")
os.replace("old.txt", "new.txt")   # replaces new.txt if present
with open("new.txt") as f:
    print(f.read())