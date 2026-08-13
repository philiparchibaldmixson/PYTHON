def printBoard(board):
    print("————————————")
    for row in board:
        print("| " + " | ".join(cell if cell != " " else " " for cell in row) + " |")
        print("————————————")


def checkWin(board, token):
    for i in range(3):
        if all(board[i][j] == token for j in range(3)):
            return True
        if all(board[j][i] == token for j in range(3)):
            return True
    if all(board[i][i] == token for i in range(3)):
        return True
    if all(board[i][2 - i] == token for i in range(3)):
        return True
    return False


def isDraw(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))


board = [[" "] * 3 for _ in range(3)]
players = ["X", "O"]
turn = 0

printBoard(board)

while True:
    token = players[turn % 2]

    while True:
        row = int(input(f"Enter a row (0, 1, or 2) for player {token}: "))
        col = int(input(f"Enter a column (0, 1, or 2) for player {token}: "))
        if 0 <= row <= 2 and 0 <= col <= 2 and board[row][col] == " ":
            break
        print("That cell is already occupied or out of range. Try again.")

    board[row][col] = token
    printBoard(board)

    if checkWin(board, token):
        print(f"{token} player won")
        break
    if isDraw(board):
        print("It's a draw!")
        break

    turn += 1
