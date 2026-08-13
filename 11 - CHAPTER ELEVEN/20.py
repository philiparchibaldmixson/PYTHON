ROWS, COLS = 6, 7


def printBoard(board):
    for row in board:
        print("|" + "|".join(cell if cell != " " else " " for cell in row) + "|")
    print("—" * (COLS * 2 + 1))


def dropDisk(board, col, token):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == " ":
            board[row][col] = token
            return row
    return -1  # column full


def checkWin(board, token):
    # horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + k] == token for k in range(4)):
                return True
    # vertical
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r + k][c] == token for k in range(4)):
                return True
    # diagonal down-right
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + k][c + k] == token for k in range(4)):
                return True
    # diagonal down-left
    for r in range(ROWS - 3):
        for c in range(3, COLS):
            if all(board[r + k][c - k] == token for k in range(4)):
                return True
    return False


def isFull(board):
    return all(board[0][c] != " " for c in range(COLS))


board = [[" "] * COLS for _ in range(ROWS)]
players = [("Red", "R"), ("Yellow", "Y")]
turn = 0

printBoard(board)

while True:
    name, token = players[turn % 2]

    while True:
        col = int(input(f"Drop a {name.lower()} disk at column (0–6): "))
        if 0 <= col <= 6 and board[0][col] == " ":
            break
        print("Invalid column or column is full. Try again.")

    dropDisk(board, col, token)
    printBoard(board)

    if checkWin(board, token):
        print(f"The {name.lower()} player won")
        break
    if isFull(board):
        print("It's a draw!")
        break

    turn += 1
