def reverse(number):
    number = abs(number)
    result = 0
    while number > 0:
        result = result * 10 + number % 10
        number //= 10
    print(result)


n = int(input("Enter an integer: "))
reverse(n)
