import random


def shuffle(m):
    for i in range(len(m) - 1, 0, -1):
        j = random.randint(0, i)
        m[i], m[j] = m[j], m[i]


m = [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]
shuffle(m)
print(m)
