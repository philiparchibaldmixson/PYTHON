def sumColumn(m, columnIndex):
    return sum(row[columnIndex] for row in m)

m = []
for i in range(3):
    row = list(map(float, input(f"Enter a 3-by-4 matrix row for row {i}: ").split()))
    m.append(row)

for j in range(4):
    print(f"Sum of the elements for column {j} is {sumColumn(m, j)}")
