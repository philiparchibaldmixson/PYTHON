decimal = int(input("Enter a decimal integer: "))

number = decimal
binary = ""

if number == 0:
    binary = "0"
else:
    while number > 0:
        binary = str(number % 2) + binary
        number //= 2

print(f"The binary value of {decimal} is {binary}")
