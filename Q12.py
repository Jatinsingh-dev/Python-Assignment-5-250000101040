with open("students.txt", "w") as f:
    for i in range(5):
        name = input("Enter student name: ")
        f.write(name + "\n")
