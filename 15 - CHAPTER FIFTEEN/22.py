def hexToDecimal(hexString):
    hexChars = "0123456789ABCDEF"
    if len(hexString) == 1:
        return hexChars.index(hexString.upper())
    return hexToDecimal(hexString[:-1]) * 16 + hexChars.index(hexString[-1].upper())

hexString = input("Enter a hex string: ")
print(f"The decimal equivalent of {hexString} is {hexToDecimal(hexString)}")
