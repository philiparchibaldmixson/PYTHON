for number in range(1, 10001):
    divisorSum = 0
    for divisor in range(1, number):
        if number % divisor == 0:
            divisorSum += divisor

    if divisorSum == number:
        print(number, "is a perfect number")
