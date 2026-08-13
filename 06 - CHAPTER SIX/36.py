import random

def getRandomUpperCaseLetter():
    return chr(random.randint(ord('A'), ord('Z')))

def getRandomDigitCharacter():
    return chr(random.randint(ord('0'), ord('9')))


print("100 uppercase letters:")
for i in range(1, 101):
    print(getRandomUpperCaseLetter(), end=" ")
    if i % 10 == 0:
        print()

print("\n100 single digits:")
for i in range(1, 101):
    print(getRandomDigitCharacter(), end=" ")
    if i % 10 == 0:
        print()
