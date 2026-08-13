count = 0
for code in range(ord('!'), ord('~') + 1):
    print(chr(code), end=" ")
    count += 1
    if count % 10 == 0:
        print()
