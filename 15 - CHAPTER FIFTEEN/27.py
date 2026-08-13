def isValid(queens, row, col):
    for i in range(row):
        if queens[i] == col or abs(queens[i] - col) == abs(i - row):
            return False
    return True

def solve(queens, row, solutions):
    if row == len(queens):
        solutions.append(queens[:])
    else:
        for col in range(len(queens)):
            if isValid(queens, row, col):
                queens[row] = col
                solve(queens, row + 1, solutions)

solutions = []
queens = [-1] * 8
solve(queens, 0, solutions)

print(f"Total solutions: {len(solutions)}")
for i, solution in enumerate(solutions):
    print(f"Solution {i + 1}: {solution}")
