def decimalToBinary(value):
    if value == 0:
        return "0"
    elif value == 1:
        return "1"
    return decimalToBinary(value // 2) + str(value % 2)

value = int(input("Enter a decimal number: "))
print(f"The binary equivalent of {value} is {decimalToBinary(value)}")
