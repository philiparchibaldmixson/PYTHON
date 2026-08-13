import random

TRIALS = 1_000_000
oddCount = 0

for _ in range(TRIALS):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    # Region 1: x < 0 and y < 0 (lower-left)
    # Region 3: x > 0 and y > 0 (upper-right)
    if (x < 0 and y < 0) or (x > 0 and y > 0):
        oddCount += 1

print(f"Number of times in odd region: {oddCount}")
print(f"Probability of falling in an odd-numbered region: {oddCount / TRIALS:.4f}")
