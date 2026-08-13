import random

n = int(input("Enter the size for the matrix: "))
matrix = [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]

for row in matrix:
    print("".join(map(str, row)))

# Check rows
row_found = False
for i, row in enumerate(matrix):
    if all(v == 0 for v in row):
        print(f"All 0s on row {i}")
        row_found = True
    elif all(v == 1 for v in row):
        print(f"All 1s on row {i}")
        row_found = True
if not row_found:
    print("No same numbers in a row")

# Check columns
col_found = False
for j in range(n):
    col = [matrix[i][j] for i in range(n)]
    if all(v == 0 for v in col):
        print(f"All 0s on column {j}")
        col_found = True
    elif all(v == 1 for v in col):
        print(f"All 1s on column {j}")
        col_found = True
if not col_found:
    print("No same numbers in a column")

# Check major diagonal (top-left to bottom-right)
diag = [matrix[i][i] for i in range(n)]
if all(v == 0 for v in diag):
    print("All 0s on the major diagonal")
elif all(v == 1 for v in diag):
    print("All 1s on the major diagonal")
else:
    print("No same numbers in the major diagonal")
