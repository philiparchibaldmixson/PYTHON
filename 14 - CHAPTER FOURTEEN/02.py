numbers = list(map(int, input("Enter integers separated by spaces: ").split()))

counts = {}
for n in numbers:
    counts[n] = counts.get(n, 0) + 1

maxCount = max(counts.values())
most = [n for n, c in counts.items() if c == maxCount]

for n in most:
    print(f"The number {n} occurs {maxCount} time(s)")
