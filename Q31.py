with open("data.txt") as f:
    print("Vowels:", sum(c in "aeiouAEIOU" for c in f.read()))