import os
if os.path.exists("data.txt"):
    print("Size:", os.path.getsize("data.txt"), "bytes")
else:
    print("File not found")