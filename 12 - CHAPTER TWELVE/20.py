import tkinter as tk
import math


class RegularPolygonCanvas(tk.Canvas):
    def __init__(self, master, numberOfSides, **kwargs):
        super().__init__(master, **kwargs)
        self._numberOfSides = numberOfSides
        self.bind("<Configure>", self._on_resize)

    @property
    def numberOfSides(self):
        return self._numberOfSides

    @numberOfSides.setter
    def numberOfSides(self, value):
        self._numberOfSides = value
        self._draw_polygon()

    def _on_resize(self, event):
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

        # Start angle offset so flat side faces down for even-sided polygons
        start_angle = -math.pi / 2

        points = []
        for i in range(n):
            angle = start_angle + 2 * math.pi * i / n
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            points.extend([x, y])

        self.create_polygon(points, outline="black", fill="white", width=2)


def main():
    root = tk.Tk()
    root.title("Regular Polygons")

    descriptions = [
        (3, "Triangle"),
        (4, "Square"),
        (5, "Pentagon"),
        (6, "Hexagon"),
        (7, "Heptagon"),
        (8, "Octagon"),
    ]

    for col, (sides, name) in enumerate(descriptions):
        frame = tk.Frame(root, padx=4, pady=4)
        frame.grid(row=0, column=col)

        canvas = RegularPolygonCanvas(frame, numberOfSides=sides,
                                      width=120, height=120, bg="white",
                                      relief="ridge", bd=1)
        canvas.pack()

        tk.Label(frame, text=name).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
