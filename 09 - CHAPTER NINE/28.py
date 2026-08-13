import tkinter as tk
import math
import random

CANVAS_WIDTH  = 500
CANVAS_HEIGHT = 460
SNAP_RADIUS   = 15   # pixels – how close to a vertex to grab it


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


def _angle_at(p, q, r):
    """Angle at vertex P in the triangle P-Q-R (radians)."""
    a = q.distance_to(r)   # side opposite P
    b = p.distance_to(r)   # side P-R
    c = p.distance_to(q)   # side P-Q
    denom = 2 * b * c
    if denom == 0:
        return 0.0
    cos_val = (b ** 2 + c ** 2 - a ** 2) / denom
    cos_val = max(-1.0, min(1.0, cos_val))
    return math.degrees(math.acos(cos_val))


class TriangleAngles(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Drag Triangle Vertices – Angles")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        margin = 80
        self.vertices = [
            Point(random.randint(margin, CANVAS_WIDTH  - margin),
                  random.randint(margin, CANVAS_HEIGHT - margin))
            for _ in range(3)
        ]

        self.dragging = None   # index of vertex being dragged

        self.canvas.bind("<Motion>",       self._on_motion)
        self.canvas.bind("<ButtonPress-1>",   self._on_press)
        self.canvas.bind("<B1-Motion>",    self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)

        self._redraw()

    # ── Drawing ──────────────────────────────────────────────────────────────
    def _redraw(self):
        self.canvas.delete("all")
        A, B, C = self.vertices

        # Triangle sides
        self.canvas.create_polygon(
            A.x, A.y, B.x, B.y, C.x, C.y,
            outline="black", fill="lightblue", width=2
        )

        # Vertex dots
        r = 5
        for p in self.vertices:
            self.canvas.create_oval(p.x - r, p.y - r, p.x + r, p.y + r,
                                    fill="red", outline="black")

        # Angle labels
        angle_a = _angle_at(A, B, C)
        angle_b = _angle_at(B, A, C)
        angle_c = _angle_at(C, A, B)

        self._draw_label(A, f"A: {angle_a:.1f}°")
        self._draw_label(B, f"B: {angle_b:.1f}°")
        self._draw_label(C, f"C: {angle_c:.1f}°")

    def _draw_label(self, p, text):
        # Offset label away from canvas center so it doesn't overlap the dot
        cx, cy = CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2
        dx = p.x - cx
        dy = p.y - cy
        mag = math.sqrt(dx * dx + dy * dy) or 1
        ox = int(dx / mag * 22)
        oy = int(dy / mag * 22)
        self.canvas.create_text(p.x + ox, p.y + oy, text=text,
                                font=("Arial", 11, "bold"), fill="darkblue")

    # ── Mouse helpers ─────────────────────────────────────────────────────────
    def _nearest_vertex(self, x, y):
        mp = Point(x, y)
        for i, v in enumerate(self.vertices):
            if v.distance_to(mp) <= SNAP_RADIUS:
                return i
        return None

    def _on_motion(self, event):
        idx = self._nearest_vertex(event.x, event.y)
        self.canvas.config(cursor="crosshair" if idx is not None else "")

    def _on_press(self, event):
        self.dragging = self._nearest_vertex(event.x, event.y)

    def _on_drag(self, event):
        if self.dragging is not None:
            v = self.vertices[self.dragging]
            v.x = max(0, min(CANVAS_WIDTH,  event.x))
            v.y = max(0, min(CANVAS_HEIGHT, event.y))
            self._redraw()

    def _on_release(self, event):
        self.dragging = None


if __name__ == "__main__":
    TriangleAngles().mainloop()
