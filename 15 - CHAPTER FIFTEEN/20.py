def decimalToHex(value):
    hexChars = "0123456789ABCDEF"
    if value < 16:
        return hexChars[value]
    return decimalToHex(value // 16) + hexChars[value % 16]

value = int(input("Enter a decimal number: "))
print(f"The hex equivalent of {value} is {decimalToHex(value)}")
