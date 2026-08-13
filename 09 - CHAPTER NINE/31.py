import tkinter as tk
import math

CANVAS_WIDTH  = 460
CANVAS_HEIGHT = 300
RADIUS        = 50
SNAP_RADIUS   = RADIUS          # click anywhere inside the blue circle to drag

# Fixed circles: (cx, cy, color)
FIXED_CIRCLES = [
    (100, 100, "red"),
    (220, 100, "green"),
    (340, 100, "yellow"),
    (160, 190, "black"),
    (280, 190, "blue"),   # index 4 – draggable
]
DRAG_INDEX = 4


class FiveCircles(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Five Filled Circles  |  Drag the blue circle")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        self.circles = list(FIXED_CIRCLES)   # mutable copy
        self.dragging = False
        self.drag_offset = (0, 0)

        self._draw_all()

        self.canvas.bind("<ButtonPress-1>",   self._on_press)
        self.canvas.bind("<B1-Motion>",       self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Motion>",          self._on_motion)

    def _draw_all(self):
        self.canvas.delete("all")
        for cx, cy, color in self.circles:
            r = RADIUS
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                                    fill=color, outline="white", width=2)

    def _hit_blue(self, x, y):
        cx, cy, _ = self.circles[DRAG_INDEX]
        return math.sqrt((x - cx) ** 2 + (y - cy) ** 2) <= SNAP_RADIUS

    def _on_motion(self, event):
        self.canvas.config(cursor="fleur" if self._hit_blue(event.x, event.y) else "")

    def _on_press(self, event):
        if self._hit_blue(event.x, event.y):
            cx, cy, _ = self.circles[DRAG_INDEX]
            self.drag_offset = (event.x - cx, event.y - cy)
            self.dragging = True

    def _on_drag(self, event):
        if self.dragging:
            ox, oy = self.drag_offset
            nx = max(RADIUS, min(CANVAS_WIDTH  - RADIUS, event.x - ox))
            ny = max(RADIUS, min(CANVAS_HEIGHT - RADIUS, event.y - oy))
            cx, cy, color = self.circles[DRAG_INDEX]
            self.circles[DRAG_INDEX] = (nx, ny, color)
            self._draw_all()

    def _on_release(self, event):
        self.dragging = False


if __name__ == "__main__":
    FiveCircles().mainloop()
