def addMatrix(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

def readMatrix(prompt):
    print(prompt)
    return [list(map(float, input(f"  Row {i}: ").split())) for i in range(3)]

a = readMatrix("Enter matrix1:")
b = readMatrix("Enter matrix2:")
c = addMatrix(a, b)

print("\nThe matrices are added as follows:")
for i in range(3):
    row_a = " ".join(f"{v}" for v in a[i])
    row_b = " ".join(f"{v}" for v in b[i])
    row_c = " ".join(f"{v}" for v in c[i])
    sep = "+" if i == 1 else " "
    eq  = "=" if i == 1 else " "
    print(f"{row_a:<20} {sep}  {row_b:<20} {eq}  {row_c}")
