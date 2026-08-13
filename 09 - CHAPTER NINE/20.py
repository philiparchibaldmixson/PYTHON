import tkinter as tk
import math

CX, CY, R = 100, 60, 50


class InsideCircle(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inside a Circle?")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=300, height=200, bg="white")
        self.canvas.pack()

        # Fixed circle
        self.canvas.create_oval(CX - R, CY - R, CX + R, CY + R,
                                outline="black", width=2)

        # Status message
        self.msg = self.canvas.create_text(
            150, 150, text="", font=("Arial", 12), fill="blue"
        )

        self.canvas.bind("<B1-Motion>", self._check)

    def _check(self, event):
        dist = math.sqrt((event.x - CX) ** 2 + (event.y - CY) ** 2)
        if dist <= R:
            text = f"({event.x}, {event.y}) is inside the circle"
        else:
            text = f"({event.x}, {event.y}) is outside the circle"
        self.canvas.itemconfig(self.msg, text=text)


if __name__ == "__main__":
    InsideCircle().mainloop()
