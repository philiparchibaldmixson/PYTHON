def count(s, ch):
    total = 0
    for c in s:
        if c == ch:
            total += 1
    return total


s = input("Enter a string: ")
ch = input("Enter a character: ")

print(f'The number of occurrences of "{ch}" in "{s}" is {count(s, ch)}')
