with open("test.txt", "w") as f:
    f.write("First\n")
with open("test.txt", "w") as f:    # overwrites
    f.write("Second\n")
with open("test.txt", "a") as f:    # adds at end
    f.write("Third\n")
with open("test.txt", "r") as f:
    print(f.read())                 # Second, Third