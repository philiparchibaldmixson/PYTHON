import tkinter as tk
import random

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 300


class RandomArrowLine(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Draw a Random Arrow Line")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        tk.Button(self, text="Draw a Random Arrow Line",
                  command=self._draw_arrow).pack(pady=8)

    def _draw_arrow(self):
        x1 = random.randint(0, CANVAS_WIDTH)
        y1 = random.randint(0, CANVAS_HEIGHT)
        x2 = random.randint(0, CANVAS_WIDTH)
        y2 = random.randint(0, CANVAS_HEIGHT)

        color = "#{:02x}{:02x}{:02x}".format(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

        self.canvas.create_line(
            x1, y1, x2, y2,
            arrow=tk.LAST,
            arrowshape=(16, 20, 6),
            fill=color,
            width=2
        )


if __name__ == "__main__":
    RandomArrowLine().mainloop()
