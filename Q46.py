import os
path = input("Directory path: ")
for name in os.listdir(path):
    if os.path.isfile(os.path.join(path, name)):
        print(name)