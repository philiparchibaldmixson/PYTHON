import random

ROWS, COLS = 4, 4

matrix = [[random.randint(0, 1) for _ in range(COLS)] for _ in range(ROWS)]

for row in matrix:
    print("".join(map(str, row)))

row_sums = [sum(row) for row in matrix]
col_sums = [sum(matrix[r][c] for r in range(ROWS)) for c in range(COLS)]

max_row = max(row_sums)
max_col = max(col_sums)

best_rows = [i for i, s in enumerate(row_sums) if s == max_row]
best_cols = [j for j, s in enumerate(col_sums) if s == max_col]

print("The largest row index:", ", ".join(map(str, best_rows)))
print("The largest column index:", ", ".join(map(str, best_cols)))
