decimal = int(input("Enter a decimal value (0 to 15): "))

if decimal < 0 or decimal > 15:
    print("Invalid input")
elif decimal < 10:
    print(f"The hex value is {decimal}")
else:
    hex_digits = {10: "A", 11: "B", 12: "C", 13: "D", 14: "E", 15: "F"}
    print(f"The hex value is {hex_digits[decimal]}")
