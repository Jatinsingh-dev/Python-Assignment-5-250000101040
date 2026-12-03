import os
f = open("temp.txt", "w")
f.write("Temporary data")
f.close()

f = open("temp.txt", "r")
print(f.read())
f.close()

os.remove("temp.txt")
print("File deleted")