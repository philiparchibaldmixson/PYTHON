import tkinter as tk
import math

CANVAS_WIDTH = 500
CANVAS_HEIGHT = 400
PIE_X, PIE_Y = 180, 200   # center of pie
PIE_R = 150                # radius

GRADES = [
    ("Project",  20, "red"),
    ("Quizzes",  10, "blue"),
    ("Midterm",  30, "green"),
    ("Final",    40, "orange"),
]


class PieChart(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Grade Pie Chart")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        canvas.pack()

        start_angle = 0.0

        for label, pct, color in GRADES:
            extent = pct / 100 * 360

            # Draw slice
            canvas.create_arc(
                PIE_X - PIE_R, PIE_Y - PIE_R,
                PIE_X + PIE_R, PIE_Y + PIE_R,
                start=start_angle, extent=extent,
                fill=color, outline="white", width=2
            )

            # Place percentage label at mid-angle inside slice
            mid_rad = math.radians(start_angle + extent / 2)
            label_r = PIE_R * 0.65
            lx = PIE_X + label_r * math.cos(mid_rad)
            ly = PIE_Y - label_r * math.sin(mid_rad)
            canvas.create_text(lx, ly, text=f"{pct}%",
                                font=("Arial", 11, "bold"), fill="white")

            start_angle += extent

        # Legend
        legend_x = PIE_X + PIE_R + 30
        legend_y = PIE_Y - PIE_R + 20
        box_size = 16
        row_gap = 28

        for i, (label, pct, color) in enumerate(GRADES):
            y = legend_y + i * row_gap
            canvas.create_rectangle(legend_x, y, legend_x + box_size,
                                    y + box_size, fill=color, outline="black")
            canvas.create_text(legend_x + box_size + 8, y + box_size // 2,
                                text=f"{label} ({pct}%)",
                                anchor="w", font=("Arial", 11))


if __name__ == "__main__":
    PieChart().mainloop()
