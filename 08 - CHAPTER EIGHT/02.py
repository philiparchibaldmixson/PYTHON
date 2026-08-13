def find(s1, s2):
    for i in range(len(s2) - len(s1) + 1):
        if s2[i:i + len(s1)] == s1:
            return i
    return -1


s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

if find(s1, s2) != -1:
    print(f'"{s1}" is a substring of "{s2}"')
else:
    print(f'"{s1}" is not a substring of "{s2}"')
