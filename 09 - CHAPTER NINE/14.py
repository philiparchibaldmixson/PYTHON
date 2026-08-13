import tkinter as tk

CANVAS_WIDTH = 400
CANVAS_HEIGHT = 400
STEP = 10


class DrawLines(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Draw Lines with Arrow Keys")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        self.x = CANVAS_WIDTH // 2
        self.y = CANVAS_HEIGHT // 2

        self.bind("<Right>", lambda e: self._draw( STEP,     0))
        self.bind("<Left>",  lambda e: self._draw(-STEP,     0))
        self.bind("<Up>",    lambda e: self._draw(    0, -STEP))
        self.bind("<Down>",  lambda e: self._draw(    0,  STEP))

        self.focus_set()

    def _draw(self, dx, dy):
        nx = self.x + dx
        ny = self.y + dy

        # Clamp to canvas boundaries
        nx = max(0, min(CANVAS_WIDTH, nx))
        ny = max(0, min(CANVAS_HEIGHT, ny))

        self.canvas.create_line(self.x, self.y, nx, ny, fill="black")
        self.x, self.y = nx, ny


if __name__ == "__main__":
    DrawLines().mainloop()
