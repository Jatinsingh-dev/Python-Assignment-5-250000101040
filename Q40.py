with open("merged.txt", "w") as out:
    for name in ["file1.txt", "file2.txt"]:
        with open(name) as f:
            out.write(f.read() + "\n")