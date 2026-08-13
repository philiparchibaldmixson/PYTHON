def countHelper(s, a, high):
    if high < 0:
        return 0
    return (1 if s[high] == a else 0) + countHelper(s, a, high - 1)

def count(s, a):
    return countHelper(s, a, len(s) - 1)

s = input("Enter a string: ")
a = input("Enter a character: ")
print(f"The number of occurrences of '{a}' in \"{s}\" is {count(s, a)}")
