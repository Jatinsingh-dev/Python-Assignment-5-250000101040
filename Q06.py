with open("data.txt", "r") as f:
    content = f.read()
    print("Total characters:", len(content))   # includes spaces and newlines
