import tkinter as tk


class Rectangle2D:
    def __init__(self, x=0, y=0, width=1, height=1):
        self.__x = x
        self.__y = y
        self.__width = width
        self.__height = height

    def getX(self): return self.__x
    def getY(self): return self.__y
    def getWidth(self): return self.__width
    def getHeight(self): return self.__height
    def setX(self, x): self.__x = x
    def setY(self, y): self.__y = y
    def setWidth(self, w): self.__width = w
    def setHeight(self, h): self.__height = h

    def containsPoint(self, x, y):
        return (abs(x - self.__x) <= self.__width / 2 and
                abs(y - self.__y) <= self.__height / 2)

    def contains(self, rect):
        return (self.__x - self.__width / 2 <= rect.getX() - rect.getWidth() / 2 and
                self.__x + self.__width / 2 >= rect.getX() + rect.getWidth() / 2 and
                self.__y - self.__height / 2 <= rect.getY() - rect.getHeight() / 2 and
                self.__y + self.__height / 2 >= rect.getY() + rect.getHeight() / 2)

    def overlaps(self, rect):
        return not (self.__x + self.__width / 2 <= rect.getX() - rect.getWidth() / 2 or
                    rect.getX() + rect.getWidth() / 2 <= self.__x - self.__width / 2 or
                    self.__y + self.__height / 2 <= rect.getY() - rect.getHeight() / 2 or
                    rect.getY() + rect.getHeight() / 2 <= self.__y - self.__height / 2)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Two Rectangles — Drag or Edit Fields")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=500, height=350, bg='white')
        self.canvas.pack()

        # --- entry fields ---
        fields_frame = tk.Frame(self)
        fields_frame.pack(pady=4)

        for col, text in enumerate(('', 'Center X', 'Center Y', 'Width', 'Height')):
            tk.Label(fields_frame, text=text, width=10).grid(row=0, column=col)

        self._vars = []
        for i, (label, x, y, w, h) in enumerate(
                [('Rect 1', 250, 175, 160, 100), ('Rect 2', 150, 120, 100, 70)]):
            tk.Label(fields_frame, text=label, width=10).grid(row=i + 1, column=0)
            row_vars = []
            for col, val in enumerate((x, y, w, h)):
                var = tk.StringVar(value=str(val))
                entry = tk.Entry(fields_frame, textvariable=var, width=10,
                                 justify='center')
                entry.grid(row=i + 1, column=col + 1, padx=3, pady=2)
                var.trace_add('write', lambda *_, v=var: self._on_field_change())
                row_vars.append(var)
            self._vars.append(row_vars)

        self.label = tk.Label(self, text="", font=('Arial', 12))
        self.label.pack(pady=4)

        self.r1 = Rectangle2D(250, 175, 160, 100)
        self.r2 = Rectangle2D(150, 120, 100, 70)

        self._dragging = None
        self._drag_offset = (0, 0)
        self._updating_fields = False

        self._draw()
        self._update_label()

        self.canvas.bind('<ButtonPress-1>', self._on_press)
        self.canvas.bind('<B1-Motion>', self._on_drag)
        self.canvas.bind('<ButtonRelease-1>', self._on_release)

    def _draw(self):
        self.canvas.delete('all')
        for rect, color in ((self.r1, 'blue'), (self.r2, 'red')):
            x, y = rect.getX(), rect.getY()
            hw, hh = rect.getWidth() / 2, rect.getHeight() / 2
            self.canvas.create_rectangle(x - hw, y - hh, x + hw, y + hh,
                                         outline=color, width=2)
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3,
                                    fill=color, outline=color)

    def _update_label(self):
        if self.r1.contains(self.r2):
            msg = "Rectangle 2 is inside Rectangle 1"
        elif self.r2.contains(self.r1):
            msg = "Rectangle 1 is inside Rectangle 2"
        elif self.r1.overlaps(self.r2):
            msg = "Two rectangles overlap"
        else:
            msg = "Two rectangles do not overlap"
        self.label.config(text=msg)

    def _sync_fields(self):
        self._updating_fields = True
        for vars_, rect in ((self._vars[0], self.r1), (self._vars[1], self.r2)):
            vars_[0].set(str(round(rect.getX(), 1)))
            vars_[1].set(str(round(rect.getY(), 1)))
            vars_[2].set(str(round(rect.getWidth(), 1)))
            vars_[3].set(str(round(rect.getHeight(), 1)))
        self._updating_fields = False

    def _read_fields(self):
        try:
            x1, y1, w1, h1 = (float(v.get()) for v in self._vars[0])
            x2, y2, w2, h2 = (float(v.get()) for v in self._vars[1])
            if w1 <= 0 or h1 <= 0 or w2 <= 0 or h2 <= 0:
                return False
        except ValueError:
            return False
        self.r1.setX(x1); self.r1.setY(y1); self.r1.setWidth(w1); self.r1.setHeight(h1)
        self.r2.setX(x2); self.r2.setY(y2); self.r2.setWidth(w2); self.r2.setHeight(h2)
        return True

    def _on_field_change(self):
        if self._updating_fields:
            return
        if self._read_fields():
            self._draw()
            self._update_label()

    def _on_press(self, event):
        if self.r2.containsPoint(event.x, event.y):
            self._dragging = self.r2
        elif self.r1.containsPoint(event.x, event.y):
            self._dragging = self.r1
        else:
            self._dragging = None
            return
        r = self._dragging
        self._drag_offset = (event.x - r.getX(), event.y - r.getY())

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
