number = int(input("Enter a three-digit integer: "))

ones = number % 10
hundreds = number // 100

if ones == hundreds:
    print(f"{number} is a palindrome")
else:
    print(f"{number} is not a palindrome")
