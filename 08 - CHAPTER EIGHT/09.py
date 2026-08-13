def binaryToDecimal(binaryString):
    result = 0
    for ch in binaryString:
        result = result * 2 + int(ch)
    return result


def decimalToHex(decimal):
    hex_digits = "0123456789ABCDEF"
    if decimal == 0:
        return "0"
    result = ""
    while decimal > 0:
        result = hex_digits[decimal % 16] + result
        decimal //= 16
    return result


def binaryToHex(binaryValue):
    return decimalToHex(binaryToDecimal(binaryValue))


binary = input("Enter a binary number: ")

print(f"The hexadecimal value of {binary} is {binaryToHex(binary)}")
