def reverseDisplay(value):
    value = abs(value)
    print(value % 10, end="")
    if value // 10 != 0:
        reverseDisplay(value // 10)

value = int(input("Enter an integer: "))
print("The reversal is: ", end="")
reverseDisplay(value)
print()
