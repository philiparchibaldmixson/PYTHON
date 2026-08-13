def getNumber(uppercaseLetter):
    if uppercaseLetter in "ABC":
        return 2
    elif uppercaseLetter in "DEF":
        return 3
    elif uppercaseLetter in "GHI":
        return 4
    elif uppercaseLetter in "JKL":
        return 5
    elif uppercaseLetter in "MNO":
        return 6
    elif uppercaseLetter in "PQRS":
        return 7
    elif uppercaseLetter in "TUV":
        return 8
    elif uppercaseLetter in "WXYZ":
        return 9


phone = input("Enter a string: ")

result = ""
for ch in phone:
    if ch.isalpha():
        result += str(getNumber(ch.upper()))
    else:
        result += ch

print(result)
