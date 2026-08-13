def sumMajorDiagonal(m):
    return sum(m[i][i] for i in range(len(m)))

m = []
for i in range(4):
    row = list(map(float, input(f"Enter a 4-by-4 matrix row for row {i + 1}: ").split()))
    m.append(row)

print(f"Sum of the elements in the major diagonal is {sumMajorDiagonal(m)}")
