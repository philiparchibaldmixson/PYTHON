# Return the number of digits in d
def getSize(d):
    return len(str(d))

# Return the first k number of digits from number.
def getPrefix(number, k):
    return int(str(number)[:k])

# Return true if the digit d is a prefix for number
def prefixMatched(number, d):
    return getPrefix(number, getSize(d)) == d

# Return this number if single digit, otherwise return sum of its two digits
def getDigit(number):
    if number < 10:
        return number
    return number // 10 + number % 10

# Get the result from Step 2: double every second digit from right to left
def sumOfDoubleEvenPlace(number):
    total = 0
    s = str(number)
    # even place from right = index from right: 2nd, 4th, 6th...
    for i in range(len(s) - 2, -1, -2):
        total += getDigit(int(s[i]) * 2)
    return total

# Return sum of odd place digits from right to left
def sumOfOddPlace(number):
    total = 0
    s = str(number)
    for i in range(len(s) - 1, -1, -2):
        total += int(s[i])
    return total

# Return true if the card number is valid
def isValid(number):
    size = getSize(number)
    if size < 13 or size > 16:
        return False
    if not (prefixMatched(number, 4) or prefixMatched(number, 5) or
            prefixMatched(number, 37) or prefixMatched(number, 6)):
        return False
    return (sumOfDoubleEvenPlace(number) + sumOfOddPlace(number)) % 10 == 0


number = int(input("Enter a credit card number as a long integer: "))
if isValid(number):
    print(f"{number} is valid")
else:
    print(f"{number} is invalid")
