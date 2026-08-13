def displayPermuationHelper(s1, s2):
    if len(s2) == 0:
        print(s1)
    else:
        for i in range(len(s2)):
            displayPermuationHelper(s1 + s2[i], s2[:i] + s2[i + 1:])

def displayPermuation(s):
    displayPermuationHelper("", s)

s = input("Enter a string: ")
print(f"All permutations of \"{s}\":")
displayPermuation(s)
