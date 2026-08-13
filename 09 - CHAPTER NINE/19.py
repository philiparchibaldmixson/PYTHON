import tkinter as tk

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 400
RADIUS        = 30
STEP          = 10


class MoveCircle(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Move a Circle  |  Arrow Keys")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        self.x = CANVAS_WIDTH  // 2
        self.y = CANVAS_HEIGHT // 2

        self.circle = self.canvas.create_oval(
            self.x - RADIUS, self.y - RADIUS,
            self.x + RADIUS, self.y + RADIUS,
            fill="yellow", outline="black", width=2
        )

        self.bind("<Left>",  lambda e: self._move(-STEP,     0))
        self.bind("<Right>", lambda e: self._move( STEP,     0))
        self.bind("<Up>",    lambda e: self._move(    0, -STEP))
        self.bind("<Down>",  lambda e: self._move(    0,  STEP))
        self.focus_set()

    def _move(self, dx, dy):
        nx = max(RADIUS, min(CANVAS_WIDTH  - RADIUS, self.x + dx))
        ny = max(RADIUS, min(CANVAS_HEIGHT - RADIUS, self.y + dy))
        self.canvas.coords(self.circle,
                           nx - RADIUS, ny - RADIUS,
                           nx + RADIUS, ny + RADIUS)
        self.x, self.y = nx, ny


if __name__ == "__main__":
    MoveCircle().mainloop()
