number = int(input("Enter a number (0 to end): "))

if number == 0:
    print("No numbers were entered")
else:
    maxNumber = number
    count = 1

    number = int(input("Enter a number (0 to end): "))
    while number != 0:
        if number > maxNumber:
            maxNumber = number
            count = 1
        elif number == maxNumber:
            count += 1
        number = int(input("Enter a number (0 to end): "))

    print(f"The largest number is {maxNumber}")
    print(f"The occurrence count of the largest number is {count}")
