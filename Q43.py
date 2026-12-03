import os
old = input("Old name: ")
new = input("New name: ")
if os.path.exists(old) and not os.path.exists(new):
    os.rename(old, new)
    print("Renamed")
else:
    print("Source missing or new name already exists")