n = 6

# Pattern A: left-aligned, each row adds one number
print("Pattern A")
for i in range(1, n + 1):
    print(" ".join(str(j) for j in range(1, i + 1)))

# Pattern B: left-aligned, each row removes one number
print("\nPattern B")
for i in range(n, 0, -1):
    print(" ".join(str(j) for j in range(1, i + 1)))

# Pattern C: right-aligned, numbers count down to 1
print("\nPattern C")
max_width = len(" ".join(str(j) for j in range(n, 0, -1)))
for i in range(1, n + 1):
    row = " ".join(str(j) for j in range(i, 0, -1))
    print(row.rjust(max_width))

# Pattern D: right-aligned, each row removes one number from the right
print("\nPattern D")
max_width = len(" ".join(str(j) for j in range(1, n + 1)))
for i in range(n, 0, -1):
    row = " ".join(str(j) for j in range(1, i + 1))
    print(row.rjust(max_width))
