import tkinter as tk

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 400
CENTER_X      = CANVAS_WIDTH  // 2
CENTER_Y      = CANVAS_HEIGHT // 2
RADIUS_STEP   = 20
INITIAL_RADIUS = 20


class DisplayCircles(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Display Circles  |  Left click: add   Right click: remove")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        self.circles = []   # stack of canvas item IDs (smallest first)

        self.canvas.bind("<Button-1>", self._add_circle)
        self.canvas.bind("<Button-3>", self._remove_circle)

        # Draw the initial circle
        self._add_circle(None)

    def _add_circle(self, event):
        r = INITIAL_RADIUS + len(self.circles) * RADIUS_STEP
        item = self.canvas.create_oval(
            CENTER_X - r, CENTER_Y - r,
            CENTER_X + r, CENTER_Y + r,
            outline="black"
        )
        # Keep larger circles below smaller ones so inner rings stay visible
        if self.circles:
            self.canvas.tag_lower(item, self.circles[-1])
        self.circles.append(item)

    def _remove_circle(self, event):
        if self.circles:
            self.canvas.delete(self.circles.pop())


if __name__ == "__main__":
    DisplayCircles().mainloop()
