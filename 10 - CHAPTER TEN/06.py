import math

primes = [2]
n = 3

while len(primes) < 50:
    is_prime = True
    for p in primes:
        if p > math.sqrt(n):
            break
        if n % p == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(n)
    n += 2  # only check odd numbers

for i, p in enumerate(primes):
    print(f"{p:4}", end="\n" if (i + 1) % 10 == 0 else "")
