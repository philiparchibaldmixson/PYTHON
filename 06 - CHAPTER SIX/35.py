import random

def getRandomUpperCaseLetter():
    return chr(random.randint(ord('A'), ord('Z')))


TOTAL = 10000
count = sum(1 for _ in range(TOTAL) if getRandomUpperCaseLetter() == 'A')

print(f"Count of A's: {count}")
print(f"Probability: {count / TOTAL * 100:.2f}%")
