import math

def gcd(numbers):
    result = numbers[0]
    for n in numbers[1:]:
        result = math.gcd(result, n)
    return result

numbers = list(map(int, input("Enter five numbers: ").split()))
print(f"The GCD of {numbers} is {gcd(numbers)}")
