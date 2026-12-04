l = [1, 2, 3, 4, 5, 6, 7]
print("Even =", sum(1 for x in l if x % 2 == 0), "Odd =", sum(1 for x in l if x % 2))
