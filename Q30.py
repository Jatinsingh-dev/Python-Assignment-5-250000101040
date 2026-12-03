f = open("data.txt", "r")
print("Closed?", f.closed)   # False
f.close()
print("Closed?", f.closed)   # True