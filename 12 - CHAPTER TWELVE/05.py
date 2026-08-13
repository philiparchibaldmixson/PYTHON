import tkinter as tk
import os

# Place x.gif, o.gif, and empty.gif in the same folder as this script.
IMAGE_DIR = os.path.dirname(os.path.abspath(__file__))


class Cell(tk.Label):
    def __init__(self, master, game, row, col):
        super().__init__(master, relief='raised', borderwidth=1)
        self.token = ' '
        self.game = game
        self.row = row
        self.col = col
        self._refresh()
        self.bind('<Button-1>', self._click)

    def _refresh(self):
        if self.game.images:
            self.config(image=self.game.images[self.token])
        else:
            self.config(
                text='' if self.token == ' ' else self.token,
                width=6, height=3,
                font=('Arial', 36, 'bold'),
                fg='blue' if self.token == 'X' else 'red',
            )

    def _click(self, event):
        if self.token == ' ' and not self.game.over:
            self.token = self.game.current_player
            self._refresh()
            self.game.after_move(self.row, self.col)


class TicTacToe(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe")
        self.resizable(False, False)
        self.current_player = 'X'
        self.over = False

        try:
            self.images = {
                ' ': tk.PhotoImage(file=os.path.join(IMAGE_DIR, 'empty.gif')),
                'X': tk.PhotoImage(file=os.path.join(IMAGE_DIR, 'x.gif')),
                'O': tk.PhotoImage(file=os.path.join(IMAGE_DIR, 'o.gif')),
            }
        except tk.TclError:
            self.images = None  # fall back to text display

        self.status = tk.Label(self, text="Player X's turn", font=('Arial', 14))
        self.status.grid(row=0, column=0, columnspan=3, pady=6)

        self.cells = []
        for r in range(3):
            row_cells = []
            for c in range(3):
                cell = Cell(self, self, r, c)
                cell.grid(row=r + 1, column=c, padx=2, pady=2)
                row_cells.append(cell)
            self.cells.append(row_cells)

    def after_move(self, row, col):
        token = self.current_player
        board = [[self.cells[r][c].token for c in range(3)] for r in range(3)]

        won = (
            all(board[row][c] == token for c in range(3)) or
            all(board[r][col] == token for r in range(3)) or
            all(board[i][i] == token for i in range(3)) or
            all(board[i][2 - i] == token for i in range(3))
        )

        if won:
            self.over = True
            self.status.config(text=f"Player {token} won the game!")
        elif all(board[r][c] != ' ' for r in range(3) for c in range(3)):
            self.over = True
            self.status.config(text="Draw — no winners!")
        else:
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            self.status.config(text=f"Player {self.current_player}'s turn")


TicTacToe().mainloop()
