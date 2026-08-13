def sumDigits(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + sumDigits(n // 10)

n = int(input("Enter an integer: "))
print(f"The sum of digits in {n} is {sumDigits(n)}")
