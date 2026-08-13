def sortColumns(m):
    rows, cols = len(m), len(m[0])
    # sort each column and rebuild the matrix
    sorted_cols = [sorted(m[r][c] for r in range(rows)) for c in range(cols)]
    return [[sorted_cols[c][r] for c in range(cols)] for r in range(rows)]


print("Enter a 3-by-3 matrix row by row:")
matrix = [list(map(float, input().split())) for _ in range(3)]

print("The column-sorted list is")
for row in sortColumns(matrix):
    print(" ".join(str(v) for v in row))
