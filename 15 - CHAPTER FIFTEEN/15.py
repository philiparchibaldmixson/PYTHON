def countHelper(chars, high):
    if high < 0:
        return 0
    return (1 if chars[high].isupper() else 0) + countHelper(chars, high - 1)

def count(chars):
    return countHelper(chars, len(chars) - 1)

chars = list(input("Enter a list of characters: "))
print(f"The number of uppercase letters is {count(chars)}")
