def isAnagram(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

if isAnagram(s1, s2):
    print(f"{s1} and {s2} are anagrams")
else:
    print(f"{s1} and {s2} are not anagrams")
