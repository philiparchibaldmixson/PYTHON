def binaryToDecimal(binaryString):
    result = 0
    for ch in binaryString:
        result = result * 2 + int(ch)
    return result


binary = input("Enter a binary string: ")

print(f"The decimal value of {binary} is {binaryToDecimal(binary)}")
