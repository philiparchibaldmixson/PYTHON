import tkinter as tk

CANVAS_WIDTH  = 500
CANVAS_HEIGHT = 200
CAR_Y         = 110      # vertical center of the car body
INITIAL_SPEED = 5        # pixels per frame
MIN_SPEED     = 1
MAX_SPEED     = 30
FRAME_MS      = 30


class RacingCar(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Racing Car  |  ↑ Faster   ↓ Slower")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="lightgray")
        self.canvas.pack()

        # Road stripe
        self.canvas.create_rectangle(0, CAR_Y + 35, CANVAS_WIDTH, CAR_Y + 40, fill="white", outline="")

        self.speed = INITIAL_SPEED
        self.x = 0          # left edge of car bounding box

        self._build_car()
        self._draw_speed_label()

        self.bind("<Up>",   self._speed_up)
        self.bind("<Down>", self._slow_down)
        self.focus_set()

        self._animate()

    # ── Car drawing ──────────────────────────────────────────────────────────
    def _build_car(self):
        """Create all car parts as canvas items stored in self.parts."""
        self.parts = {}

        # Body (lower rectangle)
        self.parts["body"] = self.canvas.create_rectangle(
            0, 0, 100, 30, fill="red", outline="black", width=2
        )
        # Cabin (upper rectangle)
        self.parts["cabin"] = self.canvas.create_rectangle(
            20, -25, 80, 0, fill="red", outline="black", width=2
        )
        # Windshields
        self.parts["front_glass"] = self.canvas.create_polygon(
            70, -22, 78, 0, 80, 0, 80, -22, fill="lightblue", outline="black"
        )
        self.parts["rear_glass"] = self.canvas.create_polygon(
            20, -22, 22, 0, 20, 0, fill="lightblue", outline="black"
        )
        # Wheels
        self.parts["wheel_fl"] = self.canvas.create_oval(
            15, 22, 35, 42, fill="black", outline="gray"
        )
        self.parts["wheel_rl"] = self.canvas.create_oval(
            65, 22, 85, 42, fill="black", outline="gray"
        )

        self._move_car_to(self.x)

    def _move_car_to(self, x):
        """Move all car parts so the car's left edge is at x."""
        for part in self.parts.values():
            coords = self.canvas.coords(part)
            # get current left-most x of bounding box
            xs = coords[0::2]
            cur_left = min(xs)
            dx = x - cur_left
            self.canvas.move(part, dx, CAR_Y - 10)

        # After initial placement subsequent calls just shift by delta
        # Recalculate using stored x
        self.x = x

    def _shift_car(self, dx):
        for part in self.parts.values():
            self.canvas.move(part, dx, 0)
        self.x += dx

    # ── Speed label ──────────────────────────────────────────────────────────
    def _draw_speed_label(self):
        if hasattr(self, "speed_label"):
            self.canvas.itemconfig(self.speed_label,
                                   text=f"Speed: {self.speed}  (↑ faster / ↓ slower)")
        else:
            self.speed_label = self.canvas.create_text(
                CANVAS_WIDTH // 2, 18,
                text=f"Speed: {self.speed}  (↑ faster / ↓ slower)",
                font=("Arial", 11), fill="black"
            )

    # ── Controls ─────────────────────────────────────────────────────────────
    def _speed_up(self, event):
        self.speed = min(self.speed + 1, MAX_SPEED)
        self._draw_speed_label()

    def _slow_down(self, event):
        self.speed = max(self.speed - 1, MIN_SPEED)
        self._draw_speed_label()

    # ── Animation ────────────────────────────────────────────────────────────
    def _animate(self):
        self._shift_car(self.speed)
        if self.x > CANVAS_WIDTH:
            self._reset_car()
        self.after(FRAME_MS, self._animate)

    def _reset_car(self):
        """Teleport the car back to the left of the canvas."""
        self._shift_car(-self.x - 110)   # move fully off-screen left, then to 0


if __name__ == "__main__":
    RacingCar().mainloop()
