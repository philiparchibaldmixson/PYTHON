def decimalToBinary(value):
    if value == 0:
        return "0"
    result = ""
    while value > 0:
        result = str(value % 2) + result
        value //= 2
    return result


value = int(input("Enter a decimal integer: "))

print(f"The binary value of {value} is {decimalToBinary(value)}")
