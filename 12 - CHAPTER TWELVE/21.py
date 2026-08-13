import tkinter as tk
import math


class RegularPolygonCanvas(tk.Canvas):
    def __init__(self, master, numberOfSides=6, **kwargs):
        super().__init__(master, **kwargs)
        self._numberOfSides = max(3, numberOfSides)
        self.bind("<Configure>", lambda e: self._draw_polygon())

    @property
    def numberOfSides(self):
        return self._numberOfSides

    @numberOfSides.setter
    def numberOfSides(self, value):
        self._numberOfSides = max(3, value)
        self._draw_polygon()

    def _draw_polygon(self):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w <= 1 or h <= 1:
            return

        cx, cy = w / 2, h / 2
        radius = min(w, h) / 2 * 0.85
        n = self._numberOfSides
        start_angle = -math.pi / 2

        points = []
        for i in range(n):
            angle = start_angle + 2 * math.pi * i / n
            points.extend([cx + radius * math.cos(angle),
                            cy + radius * math.sin(angle)])

        self.create_polygon(points, outline="black", fill="white", width=2)

        # Show side count in centre
        self.create_text(cx, cy, text=f"n = {n}", font=("Arial", 14))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Regular Polygon")

        self.canvas = RegularPolygonCanvas(self, numberOfSides=6,
                                           width=300, height=300, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=(0, 10))

        tk.Button(btn_frame, text="-1", width=6,
                  command=self._decrease).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="+1", width=6,
                  command=self._increase).pack(side=tk.LEFT, padx=10)

        # Mouse buttons: right = increase, left = decrease
        self.canvas.bind("<Button-3>", lambda e: self._increase())
        self.canvas.bind("<Button-1>", lambda e: self._decrease())

        # Arrow keys
        self.bind("<Up>", lambda e: self._increase())
        self.bind("<Down>", lambda e: self._decrease())

        self.canvas.focus_set()

    def _increase(self):
        self.canvas.numberOfSides += 1

    def _decrease(self):
        self.canvas.numberOfSides -= 1


if __name__ == "__main__":
    App().mainloop()
