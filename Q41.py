name = input("Enter filename: ")
try:
    with open(name):
        print("File exists")
except FileNotFoundError:
    print("File does not exist")