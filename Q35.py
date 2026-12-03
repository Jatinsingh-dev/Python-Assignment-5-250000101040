import string
word = input("Enter word: ").lower()
with open("data.txt") as f:
    words = [w.strip(string.punctuation) for w in f.read().lower().split()]
print("Word exists" if word in words else "Word not found")