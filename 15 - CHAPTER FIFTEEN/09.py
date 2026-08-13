def reverseDisplay(value):
    if len(value) == 1:
        print(value, end="")
    else:
        print(value[-1], end="")
        reverseDisplay(value[:-1])

value = input("Enter a string: ")
print("The reversal is: ", end="")
reverseDisplay(value)
print()
