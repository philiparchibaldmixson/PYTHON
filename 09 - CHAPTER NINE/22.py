import tkinter as tk
import math

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 350
PIVOT_X       = CANVAS_WIDTH  // 2
PIVOT_Y       = 40
ROD_LENGTH    = 200
BOB_RADIUS    = 20
FRAME_MS      = 30

AMPLITUDE     = math.radians(60)   # max swing angle (60 degrees)
BASE_SPEED    = 0.04               # radians per frame (base)
SPEED_STEP    = 0.01
MIN_SPEED     = 0.005
MAX_SPEED     = 0.15


class Pendulum(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pendulum  |  ↑↓ Speed   S Stop   R Resume")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        # Pivot support
        self.canvas.create_rectangle(PIVOT_X - 15, 10, PIVOT_X + 15, PIVOT_Y,
                                     fill="gray", outline="black")

        # Pendulum parts (will be repositioned each frame)
        self.rod = self.canvas.create_line(0, 0, 0, 0, width=3, fill="black")
        self.bob = self.canvas.create_oval(0, 0, 0, 0, fill="blue", outline="black", width=2)

        # Speed label
        self.speed_label = self.canvas.create_text(
            CANVAS_WIDTH // 2, CANVAS_HEIGHT - 15,
            text="", font=("Arial", 11), fill="black"
        )

        self.phase   = 0.0
        self.speed   = BASE_SPEED
        self.running = True

        self.bind("<Up>",   self._speed_up)
        self.bind("<Down>", self._slow_down)
        self.bind("<s>",    self._stop)
        self.bind("<S>",    self._stop)
        self.bind("<r>",    self._resume)
        self.bind("<R>",    self._resume)
        self.focus_set()

        self._update_speed_label()
        self._animate()

    def _bob_position(self):
        angle = AMPLITUDE * math.sin(self.phase)
        bx = PIVOT_X + ROD_LENGTH * math.sin(angle)
        by = PIVOT_Y + ROD_LENGTH * math.cos(angle)
        return bx, by

    def _draw(self):
        bx, by = self._bob_position()
        self.canvas.coords(self.rod, PIVOT_X, PIVOT_Y, bx, by)
        self.canvas.coords(self.bob,
                           bx - BOB_RADIUS, by - BOB_RADIUS,
                           bx + BOB_RADIUS, by + BOB_RADIUS)

    def _animate(self):
        if self.running:
            self.phase += self.speed
        self._draw()
        self.after(FRAME_MS, self._animate)

    def _speed_up(self, event):
        self.speed = min(self.speed + SPEED_STEP, MAX_SPEED)
        self._update_speed_label()

    def _slow_down(self, event):
        self.speed = max(self.speed - SPEED_STEP, MIN_SPEED)
        self._update_speed_label()

    def _stop(self, event):
        self.running = False
        self._update_speed_label()

    def _resume(self, event):
        self.running = True
        self._update_speed_label()

    def _update_speed_label(self):
        status = "Running" if self.running else "Stopped"
        self.canvas.itemconfig(
            self.speed_label,
            text=f"Speed: {self.speed:.3f}  |  {status}  (↑↓ speed  S stop  R resume)"
        )


if __name__ == "__main__":
    Pendulum().mainloop()
