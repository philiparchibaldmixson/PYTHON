import tkinter as tk


class Rectangle2D:
    def __init__(self, x, y, width, height):
        """x, y are the upper-left corner coordinates."""
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def contains(self, px, py):
        return (self.x <= px <= self.x + self.width and
                self.y <= py <= self.y + self.height)


CX, CY  = 100, 60
W, H    = 100, 40
rect    = Rectangle2D(CX - W // 2, CY - H // 2, W, H)


class InsideRectangle(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inside a Rectangle?")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=300, height=200, bg="white")
        self.canvas.pack()

        # Fixed rectangle
        self.canvas.create_rectangle(
            rect.x, rect.y,
            rect.x + rect.width, rect.y + rect.height,
            outline="black", width=2
        )

        # Status message
        self.msg = self.canvas.create_text(
            150, 155, text="", font=("Arial", 12), fill="blue"
        )

        self.canvas.bind("<Motion>", self._check)

    def _check(self, event):
        if rect.contains(event.x, event.y):
            text = f"({event.x}, {event.y}) is inside the rectangle"
        else:
            text = f"({event.x}, {event.y}) is outside the rectangle"
        self.canvas.itemconfig(self.msg, text=text)


if __name__ == "__main__":
    InsideRectangle().mainloop()
