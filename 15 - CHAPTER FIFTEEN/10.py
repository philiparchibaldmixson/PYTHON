def count(s, a):
    if len(s) == 0:
        return 0
    return (1 if s[0] == a else 0) + count(s[1:], a)

s = input("Enter a string: ")
a = input("Enter a character: ")
print(f"The number of occurrences of '{a}' in \"{s}\" is {count(s, a)}")
