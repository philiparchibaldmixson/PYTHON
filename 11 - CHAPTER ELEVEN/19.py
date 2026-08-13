def isConsecutiveFour(values):
    rows = len(values)
    cols = len(values[0])

    for r in range(rows):
        for c in range(cols):
            v = values[r][c]
            # horizontal
            if c + 3 < cols and all(values[r][c + k] == v for k in range(1, 4)):
                return True
            # vertical
            if r + 3 < rows and all(values[r + k][c] == v for k in range(1, 4)):
                return True
            # diagonal down-right
            if r + 3 < rows and c + 3 < cols and all(values[r + k][c + k] == v for k in range(1, 4)):
                return True
            # diagonal down-left
            if r + 3 < rows and c - 3 >= 0 and all(values[r + k][c - k] == v for k in range(1, 4)):
                return True
    return False


rows = int(input("Enter the number of rows: "))
cols = int(input("Enter the number of columns: "))
values = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i}: ").split()))
    values.append(row)

print(isConsecutiveFour(values))
