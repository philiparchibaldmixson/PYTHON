digits = input("Enter the first 12 digits of an ISBN-13 as a string: ")

total = sum(int(digits[i]) * (3 if i % 2 == 1 else 1) for i in range(12))

checksum = (10 - total % 10) % 10

print(f"The ISBN-13 number is {digits}{checksum}")
