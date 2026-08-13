import random

SIZE = 6
matrix = [[random.randint(0, 1) for _ in range(SIZE)] for _ in range(SIZE)]

for row in matrix:
    print(" ".join(map(str, row)))

rows_even = all(sum(row) % 2 == 0 for row in matrix)
cols_even = all(sum(matrix[r][c] for r in range(SIZE)) % 2 == 0 for c in range(SIZE))

if rows_even and cols_even:
    print("Every row and every column has an even number of 1s")
else:
    if not rows_even:
        print("Not every row has an even number of 1s")
    if not cols_even:
        print("Not every column has an even number of 1s")
