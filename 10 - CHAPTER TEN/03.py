numbers = list(map(int, input("Enter integers between 1 and 100: ").split()))

counts = [0] * 101
for n in numbers:
    counts[n] += 1

for i in range(1, 101):
    if counts[i] == 1:
        print(f"{i} occurs 1 time")
    elif counts[i] > 1:
        print(f"{i} occurs {counts[i]} times")
