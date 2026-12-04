s = input("String: ")
freq = {}
for c in s:
    freq[c] = freq.get(c, 0) + 1
for k, v in freq.items():
    print(repr(k), v)
