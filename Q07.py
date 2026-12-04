s = input("String: ")
d = sum(c.isdigit() for c in s)
a = sum(c.isalpha() for c in s)
print("Digits =", d, "Alphabets =", a, "Special =", len(s) - d - a)
