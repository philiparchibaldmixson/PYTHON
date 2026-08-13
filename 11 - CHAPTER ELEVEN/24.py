VALID = set(range(1, 10))

grid = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


def isValidSolution(grid):
    # Check every row
    for row in grid:
        if set(row) != VALID:
            return False
    # Check every column
    for c in range(9):
        if {grid[r][c] for r in range(9)} != VALID:
            return False
    # Check every 3x3 box
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = {grid[br + r][bc + c] for r in range(3) for c in range(3)}
            if box != VALID:
                return False
    return True


if isValidSolution(grid):
    print("Valid Sudoku solution")
else:
    print("Invalid Sudoku solution")
