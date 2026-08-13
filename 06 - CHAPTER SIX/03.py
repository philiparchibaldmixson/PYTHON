# Return the reversal of an integer, e.g. reverse(456) returns 654
def reverse(number):
    number = abs(number)
    result = 0
    while number > 0:
        result = result * 10 + number % 10
        number //= 10
    return result


# Return true if number is a palindrome
def isPalindrome(number):
    return abs(number) == reverse(number)


n = int(input("Enter an integer: "))
if isPalindrome(n):
    print(f"{n} is a palindrome")
else:
    print(f"{n} is not a palindrome")
