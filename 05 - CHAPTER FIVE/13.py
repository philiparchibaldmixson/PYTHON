count = 0
for n in range(100, 201):
    if (n % 5 == 0) != (n % 6 == 0):
        print(n, end=" ")
        count += 1
        if count % 10 == 0:
            print()
