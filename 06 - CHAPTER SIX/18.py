import random

def printMatrix(n):
    for i in range(n):
        print(" ".join(str(random.randint(0, 1)) for _ in range(n)))


n = int(input("Enter n: "))
printMatrix(n)
