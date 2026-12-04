t = (1, 2, 3)
try:
    t[0] = 9
except TypeError as e:
    print("Error:", e)
t = t + (4,)
print("New tuple:", t)
