def sqrt(n):
    lastGuess = 1.0
    nextGuess = (lastGuess + n / lastGuess) / 2
    while abs(nextGuess - lastGuess) >= 0.0001:
        lastGuess = nextGuess
        nextGuess = (lastGuess + n / lastGuess) / 2
    return nextGuess


n = float(input("Enter a number: "))
print(f"The square root of {n} is {sqrt(n)}")
