def countLetters(s):
    total = 0
    for ch in s:
        if ch.isalpha():
            total += 1
    return total


s = input("Enter a string: ")

print(f'The number of letters in "{s}" is {countLetters(s)}')
