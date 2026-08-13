def gcd(m, n):
    if m % n == 0:
        return n
    return gcd(n, m % n)

m = int(input("Enter first integer: "))
n = int(input("Enter second integer: "))
print(f"The GCD of {m} and {n} is {gcd(m, n)}")
