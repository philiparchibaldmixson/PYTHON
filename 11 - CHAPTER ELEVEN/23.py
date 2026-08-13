SIZE = 6
matrix = []
print(f"Enter a {SIZE}x{SIZE} matrix row by row (space-separated 0s and 1s):")
for i in range(SIZE):
    row = list(map(int, input(f"Row {i}: ").split()))
    matrix.append(row)

# Find the first row and first column with an odd number of 1s
flipped_row = next(r for r in range(SIZE) if sum(matrix[r]) % 2 != 0)
flipped_col = next(c for c in range(SIZE) if sum(matrix[r][c] for r in range(SIZE)) % 2 != 0)

print(f"The flipped cell is at ({flipped_row}, {flipped_col})")
