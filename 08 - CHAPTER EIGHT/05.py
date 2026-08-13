def count(s1, s2):
    total = 0
    i = 0
    while i <= len(s1) - len(s2):
        if s1[i:i + len(s2)] == s2:
            total += 1
            i += len(s2)  # skip past the match (non-overlapping)
        else:
            i += 1
    return total


s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

print(f'"{s2}" occurs {count(s1, s2)} time(s) in "{s1}"')
