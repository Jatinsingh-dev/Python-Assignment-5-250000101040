import os, time
with open("data.txt") as f:
    print("Name:", f.name)
    print("Mode:", f.mode)
    print("Encoding:", f.encoding)
print("Size:", os.path.getsize("data.txt"), "bytes")
print("Modified:", time.ctime(os.path.getmtime("data.txt")))