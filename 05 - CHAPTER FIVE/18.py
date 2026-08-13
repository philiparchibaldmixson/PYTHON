n = int(input("Enter an integer: "))

factors = []
d = 2
while d <= n:
    if n % d == 0:
        factors.append(d)
        n //= d
    else:
        d += 1

print(", ".join(str(f) for f in factors))
