def binaryToDecimal(binaryString):
    if len(binaryString) == 1:
        return int(binaryString)
    return binaryToDecimal(binaryString[:-1]) * 2 + int(binaryString[-1])

binaryString = input("Enter a binary string: ")
print(f"The decimal equivalent of {binaryString} is {binaryToDecimal(binaryString)}")
