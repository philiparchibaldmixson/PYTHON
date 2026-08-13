import tkinter as tk
import random

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 400
NUM_BALLS     = 10
BALL_RADIUS   = 20


class RandomBalls(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Random Colored Balls")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        canvas.pack()

        for _ in range(NUM_BALLS):
            r = BALL_RADIUS
            x = random.randint(r, CANVAS_WIDTH  - r)
            y = random.randint(r, CANVAS_HEIGHT - r)
            color = "#{:02x}{:02x}{:02x}".format(
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )
            canvas.create_oval(x - r, y - r, x + r, y + r,
                               fill=color, outline="black")


if __name__ == "__main__":
    RandomBalls().mainloop()
