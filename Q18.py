name = input("Name: ")
roll = input("Roll number: ")
marks = input("Marks: ")
with open("student.txt", "w") as f:
    f.write(f"Name: {name}\nRoll No: {roll}\nMarks: {marks}\n")