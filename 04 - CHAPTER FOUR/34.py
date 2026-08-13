hex_char = input("Enter a hex character: ").strip()

if len(hex_char) != 1:
    print("Invalid input")
elif hex_char.isdigit():
    print(f"The decimal value is {int(hex_char)}")
elif hex_char.upper() in "ABCDEF":
    print(f"The decimal value is {ord(hex_char.upper()) - ord('A') + 10}")
else:
    print("Invalid input")
