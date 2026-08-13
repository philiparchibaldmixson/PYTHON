import math

def mean(x):
    return sum(x) / len(x)

def deviation(x):
    m = mean(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))

numbers = list(map(float, input("Enter numbers: ").split()))
print(f"The mean is {mean(numbers):.2f}")
print(f"The standard deviation is {deviation(numbers):.5f}")
