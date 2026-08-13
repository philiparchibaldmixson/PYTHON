def locateLargest(a):
    max_row, max_col = 0, 0
    for i in range(len(a)):
        for j in range(len(a[i])):
            if a[i][j] > a[max_row][max_col]:
                max_row, max_col = i, j
    return [max_row, max_col]


rows = int(input("Enter the number of rows in the list: "))
matrix = []
for _ in range(rows):
    row = list(map(float, input("Enter a row: ").split()))
    matrix.append(row)

location = locateLargest(matrix)
print(f"The location of the largest element is at ({location[0]}, {location[1]})")
