digits = input("Enter the first 9 digits of an ISBN-10 as a string: ")

checksum = sum(int(digits[i]) * (i + 1) for i in range(9)) % 11

last = "X" if checksum == 10 else str(checksum)

print(f"The ISBN-10 number is {digits}{last}")
