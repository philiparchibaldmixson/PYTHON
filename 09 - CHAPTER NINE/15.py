import tkinter as tk

CANVAS_SIZE = 400
CENTER = CANVAS_SIZE // 2
RADIUS = 160
BLADE_EXTENT = 60      # degrees each blade spans
NUM_BLADES = 4


class StillFan(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Still Fan")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white")
        canvas.pack()

        # Outer enclosing circle
        canvas.create_oval(
            CENTER - RADIUS, CENTER - RADIUS,
            CENTER + RADIUS, CENTER + RADIUS,
            outline="black"
        )

        # Draw blades evenly spaced around the circle
        for i in range(NUM_BLADES):
            start = i * (360 // NUM_BLADES)
            canvas.create_arc(
                CENTER - RADIUS, CENTER - RADIUS,
                CENTER + RADIUS, CENTER + RADIUS,
                start=start, extent=BLADE_EXTENT,
                fill="gray", outline="black", style=tk.PIESLICE
            )

        # Center hub
        hub_r = 8
        canvas.create_oval(
            CENTER - hub_r, CENTER - hub_r,
            CENTER + hub_r, CENTER + hub_r,
            fill="black"
        )


if __name__ == "__main__":
    StillFan().mainloop()
