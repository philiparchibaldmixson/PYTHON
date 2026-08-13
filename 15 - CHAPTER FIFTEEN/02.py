def fib(n):
    if n == 0:
        return 0
    f0, f1 = 0, 1
    for i in range(2, n + 1):
        currentFib = f0 + f1
        f0 = f1
        f1 = currentFib
    return f1

n = int(input("Enter an index: "))
print(f"The Fibonacci number at index {n} is {fib(n)}")
