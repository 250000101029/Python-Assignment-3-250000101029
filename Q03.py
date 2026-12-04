s = input("String: ").lower()
v = sum(1 for c in s if c in "aeiou")
c = sum(1 for ch in s if ch.isalpha() and ch not in "aeiou")
print("Vowels =", v, "Consonants =", c)
