def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def isEmirp(n):
    if not isPrime(n):
        return False
    reversed_n = int(str(n)[::-1])
    return reversed_n != n and isPrime(reversed_n)


count = 0
n = 2
while count < 100:
    if isEmirp(n):
        print(f"{n:6}", end="")
        count += 1
        if count % 10 == 0:
            print()
    n += 1
