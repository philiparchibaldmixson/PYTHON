import tkinter as tk

CANVAS_WIDTH = 500
CANVAS_HEIGHT = 350
MARGIN_LEFT = 60
MARGIN_BOTTOM = 60
MARGIN_TOP = 30
MARGIN_RIGHT = 20

GRADES = [
    ("Project",  20, "red"),
    ("Quizzes",  10, "blue"),
    ("Midterm",  30, "green"),
    ("Final",    40, "orange"),
]


class BarChart(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Grade Bar Chart")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        canvas.pack()

        chart_width  = CANVAS_WIDTH  - MARGIN_LEFT - MARGIN_RIGHT
        chart_height = CANVAS_HEIGHT - MARGIN_TOP  - MARGIN_BOTTOM

        num_bars = len(GRADES)
        bar_width = chart_width // (num_bars * 2)   # bar + gap pattern
        group_width = chart_width // num_bars

        # Y-axis
        canvas.create_line(MARGIN_LEFT, MARGIN_TOP,
                           MARGIN_LEFT, MARGIN_TOP + chart_height, width=2)
        # X-axis
        canvas.create_line(MARGIN_LEFT, MARGIN_TOP + chart_height,
                           MARGIN_LEFT + chart_width, MARGIN_TOP + chart_height, width=2)

        # Y-axis ticks and labels (0% to 100% in steps of 20)
        for pct in range(0, 101, 20):
            y = MARGIN_TOP + chart_height - (pct / 100) * chart_height
            canvas.create_line(MARGIN_LEFT - 5, y, MARGIN_LEFT, y)
            canvas.create_text(MARGIN_LEFT - 8, y, text=f"{pct}%", anchor="e", font=("Arial", 9))

        # Bars
        for i, (label, pct, color) in enumerate(GRADES):
            bar_x0 = MARGIN_LEFT + i * group_width + (group_width - bar_width) // 2
            bar_x1 = bar_x0 + bar_width
            bar_y0 = MARGIN_TOP + chart_height - (pct / 100) * chart_height
            bar_y1 = MARGIN_TOP + chart_height

            canvas.create_rectangle(bar_x0, bar_y0, bar_x1, bar_y1, fill=color, outline="black")

            # Percentage label above bar
            canvas.create_text((bar_x0 + bar_x1) // 2, bar_y0 - 8,
                                text=f"{pct}%", font=("Arial", 10, "bold"))

            # Category label below x-axis
            canvas.create_text((bar_x0 + bar_x1) // 2, MARGIN_TOP + chart_height + 20,
                                text=label, font=("Arial", 10))


if __name__ == "__main__":
    BarChart().mainloop()
