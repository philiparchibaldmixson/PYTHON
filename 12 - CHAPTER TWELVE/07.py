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
        self.title("Two Rectangles — Drag to Check Intersection")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=500, height=400, bg='white')
        self.canvas.pack()

        self.label = tk.Label(self, text="", font=('Arial', 13))
        self.label.pack(pady=4)

        # Fixed rectangle 1, draggable rectangle 2
        self.r1 = Rectangle2D(250, 200, 160, 100)
        self.r2 = Rectangle2D(150, 130, 100, 70)

        self._drag_offset = None

        self._draw()
        self._update_label()

        self.canvas.bind('<ButtonPress-1>', self._on_press)
        self.canvas.bind('<B1-Motion>', self._on_drag)

    def _draw(self):
        self.canvas.delete('all')
        for rect, color in ((self.r1, 'blue'), (self.r2, 'red')):
            x, y = rect.getX(), rect.getY()
            w, h = rect.getWidth() / 2, rect.getHeight() / 2
            self.canvas.create_rectangle(x - w, y - h, x + w, y + h,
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

    def _on_press(self, event):
        if self.r2.containsPoint(event.x, event.y):
            self._drag_offset = (event.x - self.r2.getX(),
                                 event.y - self.r2.getY())

    def _on_drag(self, event):
        if self._drag_offset is None:
            return
        ox, oy = self._drag_offset
        self.r2.setX(event.x - ox)
        self.r2.setY(event.y - oy)
        self._draw()
        self._update_label()


App().mainloop()
