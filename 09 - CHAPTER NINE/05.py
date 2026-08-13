import tkinter as tk

ROWS = 8
COLS = 8
CELL_SIZE = 60


class Checkerboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Checkerboard")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE)
        canvas.pack()

        for row in range(ROWS):
            for col in range(COLS):
                x0 = col * CELL_SIZE
                y0 = row * CELL_SIZE
                x1 = x0 + CELL_SIZE
                y1 = y0 + CELL_SIZE
                color = "white" if (row + col) % 2 == 0 else "black"
                canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")


if __name__ == "__main__":
    Checkerboard().mainloop()
