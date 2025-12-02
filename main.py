# 1
sonlar = [1, 2, 3, 4, 5]

kvadratlar = list(map(lambda x: x**2, sonlar))
print(kvadratlar)

# 2
sozlar = ["salom", "dunyo", "python"]

katta = list(map(lambda x: x.upper(), sozlar))
print(katta)

# 3
sonlar = [3, 6, 9, 12]

ikkiga = list(map(lambda x: x * 2, sonlar))
print(ikkiga)

# 4
sozlar = ["salom", "hello", "map"]

uzunliklar = list(map(lambda x: len(x), sozlar))
print(uzunliklar)

# 5
a = [1, 2, 3]
b = [4, 5, 6]

yigindi = list(map(lambda x, y: x + y, a, b))
print(yigindi)
