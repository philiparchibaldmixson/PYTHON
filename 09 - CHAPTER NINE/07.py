import tkinter as tk

ROWS = 10
COLS = 10
CELL_SIZE = 40
WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE


class GridDisplay(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Display a Grid")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=WIDTH, height=HEIGHT, bg="white")
        canvas.pack()

        # Vertical lines (red)
        for col in range(COLS + 1):
            x = col * CELL_SIZE
            canvas.create_line(x, 0, x, HEIGHT, fill="red")

        # Horizontal lines (blue)
        for row in range(ROWS + 1):
            y = row * CELL_SIZE
            canvas.create_line(0, y, WIDTH, y, fill="blue")


if __name__ == "__main__":
    GridDisplay().mainloop()
