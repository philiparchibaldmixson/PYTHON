import tkinter as tk
import math

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 300
SNAP_RADIUS   = 12
DOT_RADIUS    = 5


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


def intersect(p1, p2, p3, p4):
    """Return the intersection Point of the lines through p1-p2 and p3-p4,
    or None if the lines are parallel."""
    a1 = p2.y - p1.y
    b1 = p1.x - p2.x
    c1 = a1 * p1.x + b1 * p1.y

    a2 = p4.y - p3.y
    b2 = p3.x - p4.x
    c2 = a2 * p3.x + b2 * p3.y

    det = a1 * b2 - a2 * b1
    if abs(det) < 1e-10:
        return None   # parallel lines

    x = (c1 * b2 - c2 * b1) / det
    y = (a1 * c2 - a2 * c1) / det
    return Point(x, y)


class IntersectingLines(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Geometry: Intersecting Lines")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        # Scale initial points (given coords are small – multiply for visibility)
        scale = 2
        self.points = [
            Point( 20 * scale,  20 * scale),   # p1 – line 1 start
            Point( 56 * scale, 130 * scale),   # p2 – line 1 end
            Point(100 * scale,  20 * scale),   # p3 – line 2 start
            Point( 16 * scale, 130 * scale),   # p4 – line 2 end
        ]

        self.dragging = None

        self.canvas.bind("<Motion>",          self._on_motion)
        self.canvas.bind("<ButtonPress-1>",   self._on_press)
        self.canvas.bind("<B1-Motion>",       self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)

        self._redraw()

    # ── Drawing ───────────────────────────────────────────────────────────────
    def _redraw(self):
        self.canvas.delete("all")
        p1, p2, p3, p4 = self.points

        # Lines
        self.canvas.create_line(p1.x, p1.y, p2.x, p2.y, fill="blue",  width=2)
        self.canvas.create_line(p3.x, p3.y, p4.x, p4.y, fill="green", width=2)

        # End-point dots and coordinate labels
        colors = ["blue", "blue", "green", "green"]
        labels = ["P1", "P2", "P3", "P4"]
        for pt, color, lbl in zip(self.points, colors, labels):
            r = DOT_RADIUS
            self.canvas.create_oval(pt.x - r, pt.y - r, pt.x + r, pt.y + r,
                                    fill=color, outline="black")
            self.canvas.create_text(pt.x + 10, pt.y - 10,
                                    text=f"{lbl}({pt.x:.0f},{pt.y:.0f})",
                                    font=("Arial", 9), fill=color, anchor="w")

        # Intersection
        ip = intersect(p1, p2, p3, p4)
        if ip is not None:
            r = DOT_RADIUS + 2
            self.canvas.create_oval(ip.x - r, ip.y - r, ip.x + r, ip.y + r,
                                    fill="red", outline="black")
            self.canvas.create_text(ip.x + 10, ip.y + 10,
                                    text=f"({ip.x:.1f}, {ip.y:.1f})",
                                    font=("Arial", 9, "bold"), fill="red", anchor="w")
        else:
            self.canvas.create_text(CANVAS_WIDTH // 2, CANVAS_HEIGHT - 12,
                                    text="Lines are parallel – no intersection",
                                    font=("Arial", 10), fill="red")

    # ── Mouse helpers ─────────────────────────────────────────────────────────
    def _nearest(self, x, y):
        mp = Point(x, y)
        for i, v in enumerate(self.points):
            if v.distance_to(mp) <= SNAP_RADIUS:
                return i
        return None

    def _on_motion(self, event):
        self.canvas.config(cursor="crosshair" if self._nearest(event.x, event.y) is not None else "")

    def _on_press(self, event):
        self.dragging = self._nearest(event.x, event.y)

    def _on_drag(self, event):
        if self.dragging is not None:
            v = self.points[self.dragging]
            v.x = max(0, min(CANVAS_WIDTH,  event.x))
            v.y = max(0, min(CANVAS_HEIGHT, event.y))
            self._redraw()

    def _on_release(self, event):
        self.dragging = None


if __name__ == "__main__":
    IntersectingLines().mainloop()
