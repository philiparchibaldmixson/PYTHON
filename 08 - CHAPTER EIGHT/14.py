def isValid(cardNumber):
    if not cardNumber.isdigit():
        return False
    return sumOfDoubleEvenPlace(cardNumber) + sumOfOddPlace(cardNumber) % 10 == 0


def sumOfDoubleEvenPlace(cardNumber):
    total = 0
    # even places from the right (index from right: 2, 4, 6, ...)
    for i in range(len(cardNumber) - 2, -1, -2):
        total += getDigit(int(cardNumber[i]) * 2)
    return total


def sumOfOddPlace(cardNumber):
    total = 0
    # odd places from the right (index from right: 1, 3, 5, ...)
    for i in range(len(cardNumber) - 1, -1, -2):
        total += int(cardNumber[i])
    return total


def getDigit(number):
    if number < 10:
        return number
    return number // 10 + number % 10


cardNumber = input("Enter a credit card number as a string: ")

if isValid(cardNumber):
    print(f"{cardNumber} is valid")
else:
    print(f"{cardNumber} is invalid")
