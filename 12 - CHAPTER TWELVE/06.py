import tkinter as tk
import math


class Circle2D:
    def __init__(self, x=0, y=0, radius=1):
        self.__x = x
        self.__y = y
        self.__radius = radius

    def getX(self): return self.__x
    def getY(self): return self.__y
    def getRadius(self): return self.__radius
    def setX(self, x): self.__x = x
    def setY(self, y): self.__y = y

    def containsPoint(self, x, y):
        return math.dist((self.__x, self.__y), (x, y)) <= self.__radius

    def overlaps(self, other):
        d = math.dist((self.__x, self.__y), (other.getX(), other.getY()))
        return d < self.__radius + other.getRadius()

    def contains(self, other):
        d = math.dist((self.__x, self.__y), (other.getX(), other.getY()))
        return d + other.getRadius() <= self.__radius


class App(tk.Tk):
    R1, R2 = 80, 50   # radii of the two circles

    def __init__(self):
        super().__init__()
        self.title("Two Circles — Drag to Check Intersection")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=500, height=400, bg='white')
        self.canvas.pack()

        self.label = tk.Label(self, text="", font=('Arial', 13))
        self.label.pack(pady=4)

        # Fixed circle 1 (center of canvas), draggable circle 2
        self.c1 = Circle2D(250, 200, self.R1)
        self.c2 = Circle2D(150, 150, self.R2)

        self._drag_start = None   # (mouse_x - cx, mouse_y - cy) offset

        self._draw()
        self._update_label()

        self.canvas.bind('<ButtonPress-1>', self._on_press)
        self.canvas.bind('<B1-Motion>', self._on_drag)

    def _draw(self):
        self.canvas.delete('all')
        for c, color in ((self.c1, 'blue'), (self.c2, 'red')):
            x, y, r = c.getX(), c.getY(), c.getRadius()
            self.canvas.create_oval(x - r, y - r, x + r, y + r,
                                    outline=color, width=2)
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3,
                                    fill=color, outline=color)

    def _update_label(self):
        if self.c1.contains(self.c2) or self.c2.contains(self.c1):
            msg = "Circle 2 is inside Circle 1" if self.c1.contains(self.c2) \
                  else "Circle 1 is inside Circle 2"
        elif self.c1.overlaps(self.c2):
            msg = "Two circles overlap"
        else:
            msg = "Two circles do not overlap"
        self.label.config(text=msg)

    def _on_press(self, event):
        # Only start drag if click is inside circle 2
        if self.c2.containsPoint(event.x, event.y):
            self._drag_start = (event.x - self.c2.getX(),
                                event.y - self.c2.getY())

    def _on_drag(self, event):
        if self._drag_start is None:
            return
        ox, oy = self._drag_start
        self.c2.setX(event.x - ox)
        self.c2.setY(event.y - oy)
        self._draw()
        self._update_label()


App().mainloop()
