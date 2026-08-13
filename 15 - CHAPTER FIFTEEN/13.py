def countUppercaseHelper(s, high):
    if high < 0:
        return 0
    return (1 if s[high].isupper() else 0) + countUppercaseHelper(s, high - 1)

def countUppercase(s):
    return countUppercaseHelper(s, len(s) - 1)

s = input("Enter a string: ")
print(f"The number of uppercase letters is {countUppercase(s)}")
