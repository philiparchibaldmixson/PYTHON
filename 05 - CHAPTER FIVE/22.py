count = 0  # Count the number of prime numbers

for number in range(2, 1001):
    isPrime = True

    divisor = 2
    while divisor <= number / 2:
        if number % divisor == 0:
            isPrime = False
            break
        divisor += 1

    if isPrime:
        print(number, end=" ")
        count += 1
        if count % 8 == 0:
            print()  # New line after every 8 primes

print()
print(f"The number of primes between 2 and 1,000 is {count}")
