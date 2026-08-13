import tkinter as tk

CANVAS_SIZE = 400
CENTER = CANVAS_SIZE // 2
RADIUS = 160
BLADE_EXTENT = 60
NUM_BLADES = 4
SPEED_MS = 20       # milliseconds between frames
ROTATION_STEP = 3   # degrees per frame


class RunningFan(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Running Fan")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white")
        self.canvas.pack()

        # Outer enclosing circle (static)
        self.canvas.create_oval(
            CENTER - RADIUS, CENTER - RADIUS,
            CENTER + RADIUS, CENTER + RADIUS,
            outline="black"
        )

        # Create blades
        self.blades = []
        for i in range(NUM_BLADES):
            blade = self.canvas.create_arc(
                CENTER - RADIUS, CENTER - RADIUS,
                CENTER + RADIUS, CENTER + RADIUS,
                start=0, extent=BLADE_EXTENT,
                fill="gray", outline="black", style=tk.PIESLICE
            )
            self.blades.append(blade)

        # Center hub (on top)
        hub_r = 8
        self.canvas.create_oval(
            CENTER - hub_r, CENTER - hub_r,
            CENTER + hub_r, CENTER + hub_r,
            fill="black"
        )

        self.angle = 0
        self._animate()

    def _animate(self):
        self.angle = (self.angle + ROTATION_STEP) % 360
        for i, blade in enumerate(self.blades):
            start = (self.angle + i * (360 // NUM_BLADES)) % 360
            self.canvas.itemconfig(blade, start=start)
        self.after(SPEED_MS, self._animate)


if __name__ == "__main__":
    RunningFan().mainloop()
