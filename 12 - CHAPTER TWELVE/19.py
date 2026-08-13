import tkinter as tk
import math


class PieChart(tk.Canvas):
    """Canvas subclass that draws a pie chart from a list of [value, title, color]."""

    def __init__(self, parent, data, width=400, height=300, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg='white', **kwargs)
        self._data   = data
        self._width  = width
        self._height = height
        self._draw()

    def _draw(self):
        w, h = self._width, self._height
        cx   = w * 0.40
        cy   = h / 2
        r    = min(cx * 0.90, cy * 0.88)

        total = sum(item[0] for item in self._data)
        start = 90   # 12 o'clock; negative extents go clockwise

        for val, title, color in self._data:
            extent = -(val / total) * 360
            self.create_arc(cx - r, cy - r, cx + r, cy + r,
                            start=start, extent=extent,
                            fill=color, outline='white', width=2,
                            style=tk.PIESLICE)

            # percentage label inside the slice (only if wedge is wide enough)
            if abs(extent) >= 20:
                mid_rad = math.radians(start + extent / 2)
                lx = cx + r * 0.60 * math.cos(mid_rad)
                ly = cy - r * 0.60 * math.sin(mid_rad)
                self.create_text(lx, ly,
                                 text=f"{val / total * 100:.1f}%",
                                 font=('Arial', 8, 'bold'), fill='white')

            start += extent

        # Legend (right side)
        leg_x = w * 0.72
        leg_y = cy - len(self._data) * 13
        for val, title, color in self._data:
            self.create_rectangle(leg_x, leg_y, leg_x + 14, leg_y + 14,
                                  fill=color, outline='black')
            self.create_text(leg_x + 18, leg_y + 7, text=title,
                             anchor='w', font=('Arial', 9))
            leg_y += 26


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pie Charts")
        self.resizable(False, False)

        data1 = [[40, "CS", "red"], [30, "IS", "blue"], [50, "IT", "yellow"]]
        data2 = [[140, "Freshman",  "red"],  [130, "Sophomore", "blue"],
                 [150, "Junior",    "yellow"], [80, "Senior",   "green"]]

        PieChart(self, data1).pack(side='left', padx=10, pady=10)
        PieChart(self, data2).pack(side='left', padx=10, pady=10)


App().mainloop()
