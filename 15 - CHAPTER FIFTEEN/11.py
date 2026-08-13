def reverseDisplayHelper(s, high):
    if high >= 0:
        print(s[high], end="")
        reverseDisplayHelper(s, high - 1)

def reverseDisplay(value):
    reverseDisplayHelper(value, len(value) - 1)

value = input("Enter a string: ")
print("The reversal is: ", end="")
reverseDisplay(value)
print()
