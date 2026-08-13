import random

counts = [0] * 10

for _ in range(1000):
    counts[random.randint(0, 9)] += 1

for i, c in enumerate(counts):
    print(f"{i} occurs {c:3} times")
