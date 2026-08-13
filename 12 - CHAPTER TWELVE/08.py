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
    def setRadius(self, r): self.__radius = r

    def containsPoint(self, x, y):
        return math.dist((self.__x, self.__y), (x, y)) <= self.__radius

    def overlaps(self, other):
        d = math.dist((self.__x, self.__y), (other.getX(), other.getY()))
        return d < self.__radius + other.getRadius()

    def contains(self, other):
        d = math.dist((self.__x, self.__y), (other.getX(), other.getY()))
        return d + other.getRadius() <= self.__radius


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Two Circles — Drag or Edit Fields")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=500, height=350, bg='white')
        self.canvas.pack()

        # --- entry fields ---
        fields_frame = tk.Frame(self)
        fields_frame.pack(pady=4)

        for col, text in enumerate(('', 'Center X', 'Center Y', 'Radius')):
            tk.Label(fields_frame, text=text, width=10).grid(row=0, column=col)

        self._vars = []
        for i, (label, x, y, r) in enumerate(
                [('Circle 1', 250, 175, 80), ('Circle 2', 150, 120, 50)]):
            tk.Label(fields_frame, text=label, width=10).grid(row=i + 1, column=0)
            row_vars = []
            for col, val in enumerate((x, y, r)):
                var = tk.StringVar(value=str(val))
                entry = tk.Entry(fields_frame, textvariable=var, width=10,
                                 justify='center')
                entry.grid(row=i + 1, column=col + 1, padx=3, pady=2)
                var.trace_add('write', lambda *_, v=var: self._on_field_change())
                row_vars.append(var)
            self._vars.append(row_vars)

        self.label = tk.Label(self, text="", font=('Arial', 12))
        self.label.pack(pady=4)

        self.c1 = Circle2D(250, 175, 80)
        self.c2 = Circle2D(150, 120, 50)

        self._dragging = None   # which circle is being dragged
        self._drag_offset = (0, 0)
        self._updating_fields = False

        self._draw()
        self._update_label()

        self.canvas.bind('<ButtonPress-1>', self._on_press)
        self.canvas.bind('<B1-Motion>', self._on_drag)
        self.canvas.bind('<ButtonRelease-1>', self._on_release)

    # --- helpers ---

    def _draw(self):
        self.canvas.delete('all')
        for c, color in ((self.c1, 'blue'), (self.c2, 'red')):
            x, y, r = c.getX(), c.getY(), c.getRadius()
            self.canvas.create_oval(x - r, y - r, x + r, y + r,
                                    outline=color, width=2)
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3,
                                    fill=color, outline=color)

    def _update_label(self):
        if self.c1.contains(self.c2):
            msg = "Circle 2 is inside Circle 1"
        elif self.c2.contains(self.c1):
            msg = "Circle 1 is inside Circle 2"
        elif self.c1.overlaps(self.c2):
            msg = "Two circles overlap"
        else:
            msg = "Two circles do not overlap"
        self.label.config(text=msg)

    def _sync_fields(self):
        """Push circle state into the entry fields without triggering redraws."""
        self._updating_fields = True
        for vars_, c in ((self._vars[0], self.c1), (self._vars[1], self.c2)):
            vars_[0].set(str(round(c.getX(), 1)))
            vars_[1].set(str(round(c.getY(), 1)))
            vars_[2].set(str(round(c.getRadius(), 1)))
        self._updating_fields = False

    def _read_fields(self):
        """Parse entry fields and update circles; returns False on invalid input."""
        try:
            x1, y1, r1 = (float(v.get()) for v in self._vars[0])
            x2, y2, r2 = (float(v.get()) for v in self._vars[1])
            if r1 <= 0 or r2 <= 0:
                return False
        except ValueError:
            return False
        self.c1.setX(x1); self.c1.setY(y1); self.c1.setRadius(r1)
        self.c2.setX(x2); self.c2.setY(y2); self.c2.setRadius(r2)
        return True

    # --- event handlers ---

    def _on_field_change(self):
        if self._updating_fields:
            return
        if self._read_fields():
            self._draw()
            self._update_label()

    def _on_press(self, event):
        if self.c2.containsPoint(event.x, event.y):
            self._dragging = self.c2
        elif self.c1.containsPoint(event.x, event.y):
            self._dragging = self.c1
        else:
            self._dragging = None
            return
        c = self._dragging
        self._drag_offset = (event.x - c.getX(), event.y - c.getY())

    def _on_drag(self, event):
        if self._dragging is None:
            return
        ox, oy = self._drag_offset
        self._dragging.setX(event.x - ox)
        self._dragging.setY(event.y - oy)
        self._draw()
        self._update_label()
        self._sync_fields()

    def _on_release(self, event):
        self._dragging = None


App().mainloop()
