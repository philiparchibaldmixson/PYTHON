def displayPattern(n):
    for i in range(1, n + 1):
        print(" ".join(str(j) for j in range(i, 0, -1)))


n = int(input("Enter a number n: "))
displayPattern(n)
