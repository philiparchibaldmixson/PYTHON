import tkinter as tk


class BarChart(tk.Canvas):
    """Canvas subclass that draws a bar chart from a list of [value, title, color]."""

    ML, MR, MT, MB = 45, 20, 30, 35   # margins: left, right, top, bottom

    def __init__(self, parent, data, width=400, height=300, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg='white', **kwargs)
        self._data   = data
        self._width  = width
        self._height = height
        self._draw()

    def _draw(self):
        ml, mr, mt, mb = self.ML, self.MR, self.MT, self.MB
        cw = self._width  - ml - mr   # drawable chart width
        ch = self._height - mt - mb   # drawable chart height

        max_val = max(item[0] for item in self._data)
        n       = len(self._data)

        # spacing: (n+1) gaps + n bars; bar_w = 2 * gap  =>  unit = cw / (3n+1)
        unit  = cw / (3 * n + 1)
        bar_w = unit * 2

        # Axes
        self.create_line(ml, mt, ml, mt + ch, width=2)
        self.create_line(ml, mt + ch, ml + cw, mt + ch, width=2)

        # Y-axis grid lines and labels (5 divisions)
        divisions = 5
        for i in range(divisions + 1):
            y   = mt + ch - (i / divisions) * ch
            val = round((i / divisions) * max_val)
            self.create_line(ml - 4, y, ml, y, width=1)
            self.create_text(ml - 6, y, text=str(val), anchor='e',
                             font=('Arial', 8))
            if i > 0:
                self.create_line(ml, y, ml + cw, y,
                                 fill='#d0d0d0', dash=(3, 3))

        # Bars
        for i, (val, title, color) in enumerate(self._data):
            bar_h = (val / max_val) * ch
            x1 = ml + unit * (i * 3 + 1)
            y1 = mt + ch - bar_h
            x2 = x1 + bar_w
            y2 = mt + ch

            self.create_rectangle(x1, y1, x2, y2,
                                  fill=color, outline='black', width=1)

            # value label above bar
            self.create_text((x1 + x2) / 2, y1 - 4, text=str(val),
                             anchor='s', font=('Arial', 9, 'bold'))

            # title label below x-axis
            self.create_text((x1 + x2) / 2, y2 + 5, text=title,
                             anchor='n', font=('Arial', 9))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bar Charts")
        self.resizable(False, False)

        data1 = [[40, "CS", "red"], [30, "IS", "blue"], [50, "IT", "yellow"]]
        data2 = [[140, "Freshman", "red"], [130, "Sophomore", "blue"],
                 [150, "Junior", "yellow"], [80, "Senior", "green"]]

        BarChart(self, data1).pack(side='left', padx=10, pady=10)
        BarChart(self, data2).pack(side='left', padx=10, pady=10)


App().mainloop()
