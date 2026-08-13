def isPrime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True


count = sum(1 for n in range(2, 10000) if isPrime(n))
print(f"The number of prime numbers less than 10,000 is {count}")
