decimal = int(input("Enter a decimal integer: "))

number = decimal
hexValue = ""
hexDigits = "0123456789ABCDEF"

if number == 0:
    hexValue = "0"
else:
    while number > 0:
        hexValue = hexDigits[number % 16] + hexValue
        number //= 16

print(f"The hexadecimal value of {decimal} is {hexValue}")
