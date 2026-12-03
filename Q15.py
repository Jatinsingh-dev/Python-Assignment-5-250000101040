text = input("Enter text to append: ")
with open("data.txt", "a") as f:
    f.write("\n" + text)