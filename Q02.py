s = input("String: ")
print("Vowels =", sum(1 for c in s.lower() if c in "aeiou"))
