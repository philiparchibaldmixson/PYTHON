import tkinter as tk

ROWS, COLS = 6, 7
CELL = 75
PAD  = 8

DISK_COLOR = {' ': '#c8c8c8', 'R': '#e02020', 'Y': '#e8c800'}


class ConnectFour(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Connect Four")
        self.resizable(False, False)

        self.status = tk.Label(self, text="", font=('Arial', 13, 'bold'))
        self.status.pack(pady=(8, 2))

        W = COLS * CELL + 2 * PAD
        H = ROWS * CELL + 2 * PAD
        self.canvas = tk.Canvas(self, width=W, height=H, bg='#1565C0')
        self.canvas.pack(padx=10)

        tk.Button(self, text="New Game", font=('Arial', 11),
                  command=self._new_game).pack(pady=8)

        self._flash_id   = None
        self._flash_on   = True
        self.board       = None
        self.current     = 0
        self.game_over   = False
        self.win_cells   = []

        self._new_game()
        self.canvas.bind('<Button-1>', self._on_click)
        self.canvas.bind('<Motion>',   self._on_hover)

    # ------------------------------------------------------------------ setup

    def _new_game(self):
        if self._flash_id:
            self.after_cancel(self._flash_id)
            self._flash_id = None
        self.board     = [[' '] * COLS for _ in range(ROWS)]
        self.current   = 0
        self.game_over = False
        self.win_cells = []
        self._hover_col = -1
        self._draw()
        self.status.config(text="Red's turn", fg='#c00000')

    # ---------------------------------------------------------------- drawing

    def _draw(self, flash_bright=True):
        self.canvas.delete('all')
        for r in range(ROWS):
            for c in range(COLS):
                x1 = PAD + c * CELL + 6
                y1 = PAD + r * CELL + 6
                x2 = x1 + CELL - 12
                y2 = y1 + CELL - 12

                token = self.board[r][c]
                color = DISK_COLOR[token]

                if (r, c) in self.win_cells:
                    color = 'white' if flash_bright else DISK_COLOR[token]
                elif (not self.game_over and token == ' '
                      and hasattr(self, '_hover_col')
                      and c == self._hover_col
                      and self._is_available(r, c)):
                    # highlight the top available cell in hovered column
                    color = '#e08080' if self.current == 0 else '#e0e050'

                self.canvas.create_oval(x1, y1, x2, y2,
                                        fill=color, outline='#1565C0', width=2)

    def _is_available(self, r, c):
        return (self.board[r][c] == ' ' and
                (r == ROWS - 1 or self.board[r + 1][c] != ' '))

    # --------------------------------------------------------------- gameplay

    def _on_hover(self, event):
        col = (event.x - PAD) // CELL
        if col != getattr(self, '_hover_col', -1):
            self._hover_col = col
            if not self.game_over:
                self._draw()

    def _on_click(self, event):
        if self.game_over:
            return
        col = (event.x - PAD) // CELL
        if col < 0 or col >= COLS:
            return
        self._drop(col)

    def _drop(self, col):
        for row in range(ROWS - 1, -1, -1):
            if self.board[row][col] == ' ':
                token = 'R' if self.current == 0 else 'Y'
                self.board[row][col] = token
                wins = self._winning_cells(row, col, token)
                if wins:
                    self.win_cells = wins
                    self.game_over = True
                    name = "Red" if self.current == 0 else "Yellow"
                    self.status.config(text=f"{name} wins!",
                                       fg='#c00000' if self.current == 0 else '#b8a000')
                    self._flash()
                elif all(self.board[0][c] != ' ' for c in range(COLS)):
                    self.game_over = True
                    self._draw()
                    self.status.config(text="Draw — no winners!", fg='black')
                else:
                    self.current = 1 - self.current
                    name = "Red" if self.current == 0 else "Yellow"
                    self.status.config(text=f"{name}'s turn",
                                       fg='#c00000' if self.current == 0 else '#b8a000')
                    self._draw()
                return

    # -------------------------------------------------------- win detection

    def _winning_cells(self, row, col, token):
        for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
            cells = []
            for sign in (1, -1):
                r, c = row, col
                while 0 <= r < ROWS and 0 <= c < COLS and self.board[r][c] == token:
                    if sign == 1:
                        cells.append((r, c))
                    else:
                        cells.insert(0, (r, c))
                    r += sign * dr
                    c += sign * dc
            # remove duplicate origin counted in both passes
            seen, unique = set(), []
            for cell in cells:
                if cell not in seen:
                    seen.add(cell)
                    unique.append(cell)
            if len(unique) >= 4:
                return unique[:4]
        return []

    # ------------------------------------------------------------ flash

    def _flash(self):
        self._flash_on = not self._flash_on
        self._draw(flash_bright=self._flash_on)
        self._flash_id = self.after(500, self._flash)


ConnectFour().mainloop()
