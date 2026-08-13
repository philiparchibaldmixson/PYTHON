def sortRows(m):
    return [sorted(row) for row in m]


print("Enter a 3-by-3 matrix row by row:")
matrix = [list(map(float, input().split())) for _ in range(3)]

print("The row-sorted list is")
for row in sortRows(matrix):
    print(" ".join(str(v) for v in row))
