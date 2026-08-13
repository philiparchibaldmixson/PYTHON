def prefix(s1, s2):
    i = 0
    while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
        i += 1
    return s1[:i]


s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

result = prefix(s1, s2)

if result:
    print(f'The common prefix is "{result}"')
else:
    print("The two strings have no common prefix")
