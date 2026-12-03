import string
with open("data.txt") as f:
    words = [w.strip(string.punctuation) for w in f.read().split()]
print("Longest word:", max(words, key=len, default="File is empty"))