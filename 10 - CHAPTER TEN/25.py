# Card values: Ace=1, 2-10=face, Jack=11, Queen=12, King=13
deck = list(range(1, 14)) * 4  # 52 cards, 4 suits each

count = 0
n = len(deck)
for i in range(n - 3):
    for j in range(i + 1, n - 2):
        for k in range(j + 1, n - 1):
            for l in range(k + 1, n):
                if deck[i] + deck[j] + deck[k] + deck[l] == 24:
                    count += 1

print(f"The number of picks with a sum of 24 is {count}")
