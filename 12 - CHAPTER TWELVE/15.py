import tkinter as tk
import colorsys

COUNT_LIMIT = 60
C_FIXED = complex(-0.3, 0.6)   # fixed c for the Julia set


def count(z0):
    # z0 is the starting point; c is fixed (Julia set variant of Mandelbrot)
    z = z0
    for i in range(COUNT_LIMIT):
        z = z * z + C_FIXED
        if abs(z) > 2:
            return i
    return COUNT_LIMIT


def iteration_color(c):
    hue = c / COUNT_LIMIT
    r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 0.9)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


class JuliaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Julia Set")
        self.resizable(False, False)

        self._status = tk.Label(self, text="Computing…", font=('Arial', 11))
        self._status.pack(pady=(6, 2))

        self.canvas = tk.Canvas(self, width=400, height=400, bg='black')
        self.canvas.pack(padx=8, pady=(0, 8))

        self.after(50, self._paint)

    def _paint(self):
        x = -2.0
        while x < 2.0:
            y = -2.0
            while y < 2.0:
                c = count(complex(x, y))
                color = "red" if c == COUNT_LIMIT else iteration_color(c)

                px = x * 100 + 200
                py = y * 100 + 200
                self.canvas.create_rectangle(px, py, px + 5, py + 5,
                                             fill=color, outline='')
                y += 0.05
            x += 0.05

        self._status.config(text=f"Julia Set  (c = {C_FIXED})")


JuliaApp().mainloop()
