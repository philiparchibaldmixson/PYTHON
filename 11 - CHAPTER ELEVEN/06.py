def multiplyMatrix(a, b):
    rows_a = len(a)
    cols_a = len(a[0])
    cols_b = len(b[0])
    c = [[sum(a[i][k] * b[k][j] for k in range(cols_a))
          for j in range(cols_b)]
         for i in range(rows_a)]
    return c


def readMatrix(name, rows, cols):
    print(f"Enter matrix{name} row by row ({rows} rows, {cols} values each):")
    matrix = []
    for _ in range(rows):
        row = list(map(float, input().split()))
        matrix.append(row)
    return matrix


def formatValue(v):
    return str(int(v)) if v == int(v) else str(round(v, 1))


def printMatrix(matrix):
    for row in matrix:
        print(" ".join(formatValue(v) for v in row))


dims1 = input("Enter rows and columns for matrix1 (e.g. 3 3): ").split()
rows1, cols1 = int(dims1[0]), int(dims1[1])

dims2 = input("Enter rows and columns for matrix2 (e.g. 3 3): ").split()
rows2, cols2 = int(dims2[0]), int(dims2[1])

a = readMatrix("1", rows1, cols1)
b = readMatrix("2", rows2, cols2)

if cols1 != rows2:
    print("Incompatible matrices: columns of matrix1 must equal rows of matrix2.")
else:
    c = multiplyMatrix(a, b)
    print("The multiplication of the matrices is")
    printMatrix(c)
