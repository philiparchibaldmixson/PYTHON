count = 0

def fib(n):
    global count
    count += 1
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

n = int(input("Enter an index for the Fibonacci number: "))
result = fib(n)
print(f"fib({n}) = {result}")
print(f"The fib function was called {count} times")
