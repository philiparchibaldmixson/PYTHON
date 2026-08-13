import tkinter as tk
import math

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 300
RADIUS        = 20
MIN_DIST      = 70    # minimum allowed distance between centers
SNAP          = RADIUS


class TwoVertices(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Two Movable Vertices")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        self.cx = [20.0,  120.0]   # centers x
        self.cy = [20.0,   50.0]   # centers y

        self.dragging    = None
        self.drag_offset = (0, 0)

        self.canvas.bind("<ButtonPress-1>",   self._on_press)
        self.canvas.bind("<B1-Motion>",       self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Motion>",          self._on_motion)

        self._redraw()

    # ── Drawing ───────────────────────────────────────────────────────────────
    def _redraw(self):
        self.canvas.delete("all")
        x0, y0 = self.cx[0], self.cy[0]
        x1, y1 = self.cx[1], self.cy[1]

        # Connecting line
        self.canvas.create_line(x0, y0, x1, y1, fill="black", width=1)

        # Distance label at midpoint, slightly above the line
        dist = math.sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        # Offset label perpendicular to the line
        angle = math.atan2(y1 - y0, x1 - x0)
        lx = mx - 12 * math.sin(angle)
        ly = my + 12 * math.cos(angle)
        self.canvas.create_text(lx, ly, text=f"{dist:.1f}",
                                font=("Arial", 10), fill="darkblue")

        # Circles
        colors = ["red", "blue"]
        for i in range(2):
            r = RADIUS
            cx, cy = self.cx[i], self.cy[i]
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                                    fill=colors[i], outline="black", width=2)

    # ── Hit detection ─────────────────────────────────────────────────────────
    def _hit(self, x, y):
        for i in range(2):
            d = math.sqrt((x - self.cx[i]) ** 2 + (y - self.cy[i]) ** 2)
            if d <= SNAP:
                return i
        return None

    # ── Events ────────────────────────────────────────────────────────────────
    def _on_motion(self, event):
        self.canvas.config(cursor="fleur" if self._hit(event.x, event.y) is not None else "")

    def _on_press(self, event):
        idx = self._hit(event.x, event.y)
        if idx is not None:
            self.dragging = idx
            self.drag_offset = (event.x - self.cx[idx], event.y - self.cy[idx])

    def _on_drag(self, event):
        if self.dragging is None:
            return
        ox, oy = self.drag_offset
        nx = max(RADIUS, min(CANVAS_WIDTH  - RADIUS, event.x - ox))
        ny = max(RADIUS, min(CANVAS_HEIGHT - RADIUS, event.y - oy))

        other = 1 - self.dragging
        ox2, oy2 = self.cx[other], self.cy[other]
        dist = math.sqrt((nx - ox2) ** 2 + (ny - oy2) ** 2)

        if dist >= MIN_DIST:
            self.cx[self.dragging] = nx
            self.cy[self.dragging] = ny
        else:
            # Push the dragged circle to the boundary at MIN_DIST from the other
            if dist > 0:
                factor = MIN_DIST / dist
                self.cx[self.dragging] = ox2 + (nx - ox2) * factor
                self.cy[self.dragging] = oy2 + (ny - oy2) * factor

        self._redraw()

    def _on_release(self, event):
        self.dragging = None


if __name__ == "__main__":
    TwoVertices().mainloop()
