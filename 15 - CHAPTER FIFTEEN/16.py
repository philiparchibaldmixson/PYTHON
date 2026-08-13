def countHelper(chars, ch, high):
    if high < 0:
        return 0
    return (1 if chars[high] == ch else 0) + countHelper(chars, ch, high - 1)

def count(chars, ch):
    return countHelper(chars, ch, len(chars) - 1)

chars = list(input("Enter a list of characters: "))
ch = input("Enter a character to search for: ")
print(f"The number of occurrences of '{ch}' is {count(chars, ch)}")
