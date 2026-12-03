lines = ["Python is easy.\n",
         "Python is powerful.\n",
         "File handling is useful.\n"]

with open("lines.txt", "w") as f:
    f.writelines(lines)
