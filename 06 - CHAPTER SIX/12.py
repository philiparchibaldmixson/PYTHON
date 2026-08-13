def printChars(ch1, ch2, numberPerLine):
    count = 0
    for code in range(ord(ch1), ord(ch2) + 1):
        print(chr(code), end=" ")
        count += 1
        if count % numberPerLine == 0:
            print()
    if count % numberPerLine != 0:
        print()


printChars('1', 'Z', 10)
