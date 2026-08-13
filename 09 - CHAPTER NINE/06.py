import tkinter as tk
import random

CELL_SIZE = 100
PADDING = 15


class TicTacToeBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe Board")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CELL_SIZE * 3, height=CELL_SIZE * 3, bg="white")
        canvas.pack()

        for row in range(3):
            for col in range(3):
                x0 = col * CELL_SIZE
                y0 = row * CELL_SIZE
                x1 = x0 + CELL_SIZE
                y1 = y0 + CELL_SIZE

                # Draw cell border
                canvas.create_rectangle(x0, y0, x1, y1, outline="black")

                if random.randint(0, 1) == 0:
                    self._draw_x(canvas, x0, y0, x1, y1)
                else:
                    self._draw_o(canvas, x0, y0, x1, y1)

    def _draw_x(self, canvas, x0, y0, x1, y1):
        p = PADDING
        canvas.create_line(x0 + p, y0 + p, x1 - p, y1 - p, fill="red", width=4)
        canvas.create_line(x1 - p, y0 + p, x0 + p, y1 - p, fill="red", width=4)

    def _draw_o(self, canvas, x0, y0, x1, y1):
        p = PADDING
        canvas.create_oval(x0 + p, y0 + p, x1 - p, y1 - p, outline="blue", width=4)


if __name__ == "__main__":
    TicTacToeBoard().mainloop()
