import tkinter as tk
import math
from datetime import datetime, timezone, timedelta


class ClockCanvas(tk.Canvas):
    """Analog clock canvas for a given UTC offset."""

    CX, CY, R = 100, 100, 85

    def __init__(self, master, city, utc_offset, **kwargs):
        super().__init__(master, width=200, height=215,
                         bg='white', highlightthickness=1,
                         highlightbackground='gray', **kwargs)
        self.city = city
        self.tz = timezone(timedelta(hours=utc_offset))
        self._tick()

    def _tick(self):
        self._draw()
        self.after(1000, self._tick)

    def _draw(self):
        self.delete('all')
        cx, cy, r = self.CX, self.CY, self.R

        # Outer ring
        self.create_oval(cx - r, cy - r, cx + r, cy + r,
                         outline='black', width=3, fill='#fffdf5')

        # Minute and hour tick marks
        for i in range(60):
            a = math.radians(i * 6 - 90)
            is_hour = (i % 5 == 0)
            inner = r - (9 if is_hour else 4)
            x1, y1 = cx + inner * math.cos(a), cy + inner * math.sin(a)
            x2, y2 = cx + r * math.cos(a),     cy + r * math.sin(a)
            self.create_line(x1, y1, x2, y2,
                             width=2 if is_hour else 1, fill='black')

        # Hour numbers
        for h in range(1, 13):
            a = math.radians(h * 30 - 90)
            nx = cx + (r - 20) * math.cos(a)
            ny = cy + (r - 20) * math.sin(a)
            self.create_text(nx, ny, text=str(h), font=('Arial', 9, 'bold'))

        now = datetime.now(self.tz)
        hr, mn, sc = now.hour % 12, now.minute, now.second

        # Hour hand
        ha = math.radians((hr + mn / 60) * 30 - 90)
        self.create_line(cx, cy,
                         cx + 45 * math.cos(ha),
                         cy + 45 * math.sin(ha),
                         width=5, fill='#222', capstyle='round')

        # Minute hand
        ma = math.radians((mn + sc / 60) * 6 - 90)
        self.create_line(cx, cy,
                         cx + 65 * math.cos(ma),
                         cy + 65 * math.sin(ma),
                         width=3, fill='#222', capstyle='round')

        # Second hand
        sa = math.radians(sc * 6 - 90)
        self.create_line(cx, cy,
                         cx + 72 * math.cos(sa),
                         cy + 72 * math.sin(sa),
                         width=1, fill='red', capstyle='round')

        # Center pin
        self.create_oval(cx - 4, cy - 4, cx + 4, cy + 4,
                         fill='black', outline='')

        # City label
        self.create_text(cx, 195, text=self.city, font=('Arial', 11, 'bold'))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("World Clocks")
        self.resizable(False, False)

        cities = [
            ("New York",  -4),   # EDT (UTC-4 in summer)
            ("London",     1),   # BST (UTC+1 in summer)
            ("Paris",      2),   # CEST (UTC+2 in summer)
            ("Tokyo",      9),   # JST (UTC+9, no DST)
        ]

        for i, (city, offset) in enumerate(cities):
            clock = ClockCanvas(self, city, offset)
            clock.grid(row=i // 2, column=i % 2, padx=10, pady=10)


App().mainloop()
