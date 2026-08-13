def isValid(queens, row, col):
    for r in range(row):
        c = queens[r]
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True

def solve(queens, row):
    if row == 8:
        return True
    for col in range(8):
        if isValid(queens, row, col):
            queens[row] = col
            if solve(queens, row + 1):
                return True
    return False

queens = [-1] * 8
solve(queens, 0)

for row in range(8):
    line = ""
    for col in range(8):
        line += "|Q" if queens[row] == col else "| "
    print(line + ("|" if row < 7 else ""))
