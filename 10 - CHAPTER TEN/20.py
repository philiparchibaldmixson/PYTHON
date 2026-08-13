def isValid(queens, row, col):
    for r in range(row):
        c = queens[r]
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True

def solve(queens, row, solutions):
    if row == 8:
        solutions.append(queens[:])
        return
    for col in range(8):
        if isValid(queens, row, col):
            queens[row] = col
            solve(queens, row + 1, solutions)

def printBoard(queens):
    for row in range(8):
        line = ""
        for col in range(8):
            line += "|Q" if queens[row] == col else "| "
        print(line + "|")
    print()

solutions = []
solve([-1] * 8, 0, solutions)

for i, s in enumerate(solutions):
    print(f"Solution {i + 1}:")
    printBoard(s)

print(f"Total solutions: {len(solutions)}")
