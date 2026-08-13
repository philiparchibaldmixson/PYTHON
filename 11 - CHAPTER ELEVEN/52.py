n = int(input("Enter number n: "))
valid = set(chr(ord('A') + i) for i in range(n))

print(f"Enter {n} rows of letters separated by spaces:")
grid = []
for _ in range(n):
    grid.append(input().split())

# Validate all characters are within the allowed set
for row in grid:
    for ch in row:
        if ch not in valid:
            print(f"Wrong input. The letters must be from A to {chr(ord('A') + n - 1)}.")
            exit()

# Check each row and column contains all n letters exactly once
for row in grid:
    if set(row) != valid or len(row) != n:
        print("The input list is not a Latin square")
        exit()

for c in range(n):
    if {grid[r][c] for r in range(n)} != valid:
        print("The input list is not a Latin square")
        exit()

print("The input list is a Latin square")
