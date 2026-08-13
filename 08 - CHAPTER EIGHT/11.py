def reverse(s):
    result = ""
    for ch in s:
        result = ch + result
    return result


s = input("Enter a string: ")

print(f"The reversed string is {reverse(s)}")
