import copy

grid = [
    [0, 0, 0,  0, 0, 0,  0, 1, 2],
    [0, 0, 0,  0, 3, 5,  0, 0, 0],
    [0, 0, 0,  6, 0, 0,  0, 7, 0],
    [7, 0, 0,  0, 0, 0,  3, 0, 0],
    [0, 0, 0,  4, 0, 0,  8, 0, 0],
    [1, 0, 0,  0, 0, 0,  0, 0, 0],
    [0, 0, 0,  1, 2, 0,  0, 0, 0],
    [0, 8, 0,  0, 0, 0,  0, 4, 0],
    [0, 5, 0,  0, 0, 0,  6, 0, 0],
]


def isValid(board, row, col, num):
    if num in board[row]:
        return False
    if num in (board[r][col] for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False
    return True


def printBoard(board):
    for r in range(9):
        row_str = ""
        for c in range(9):
            row_str += str(board[r][c]) + " "
            if c in (2, 5):
                row_str += " "
        print(row_str)
        if r in (2, 5):
            print()


solutions = []

def solve(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for num in range(1, 10):
                    if isValid(board, r, c, num):
                        board[r][c] = num
                        solve(board)
                        board[r][c] = 0
                return  # backtrack
    solutions.append(copy.deepcopy(board))


solve(grid)

print(f"Total number of solutions: {len(solutions)}")

for i, solution in enumerate(solutions[:2]):
    print(f"\nSolution {i + 1}:")
    printBoard(solution)
