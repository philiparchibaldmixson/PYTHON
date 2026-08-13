def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


print(f"{'p':<9} {'2^p - 1'}")
print("-" * 20)
for p in range(2, 32):
    mersenne = 2 ** p - 1
    if isPrime(mersenne):
        print(f"{p:<9} {mersenne}")
