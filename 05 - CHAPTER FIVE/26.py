total = 0.0

for i in range(1, 98, 2):
    total += i / (i + 2)

print(f"The sum of the series is {total:.6f}")
