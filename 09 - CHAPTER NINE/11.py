import tkinter as tk
import math
from datetime import datetime

CANVAS_SIZE = 400
CENTER = CANVAS_SIZE // 2
RADIUS = 160


class ClockApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Clock")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white")
        self.canvas.pack()

        self._tick()

    def _tick(self):
        self.canvas.delete("all")
        self._draw_face()
        self._draw_hands(datetime.now())
        self.after(1000, self._tick)

    def _draw_face(self):
        # Outer circle
        self.canvas.create_oval(
            CENTER - RADIUS, CENTER - RADIUS,
            CENTER + RADIUS, CENTER + RADIUS,
            outline="black", width=3
        )

        # Hour tick marks and numbers
        for h in range(1, 13):
            angle = math.radians(h * 30 - 90)
            # Tick
            x0 = CENTER + (RADIUS - 20) * math.cos(angle)
            y0 = CENTER + (RADIUS - 20) * math.sin(angle)
            x1 = CENTER + RADIUS * math.cos(angle)
            y1 = CENTER + RADIUS * math.sin(angle)
            self.canvas.create_line(x0, y0, x1, y1, width=2)
            # Number
            nx = CENTER + (RADIUS - 36) * math.cos(angle)
            ny = CENTER + (RADIUS - 36) * math.sin(angle)
            self.canvas.create_text(nx, ny, text=str(h), font=("Arial", 12, "bold"))

        # Minute tick marks
        for m in range(60):
            if m % 5 == 0:
                continue
            angle = math.radians(m * 6 - 90)
            x0 = CENTER + (RADIUS - 10) * math.cos(angle)
            y0 = CENTER + (RADIUS - 10) * math.sin(angle)
            x1 = CENTER + RADIUS * math.cos(angle)
            y1 = CENTER + RADIUS * math.sin(angle)
            self.canvas.create_line(x0, y0, x1, y1, width=1)

        # Center dot
        self.canvas.create_oval(CENTER - 5, CENTER - 5, CENTER + 5, CENTER + 5, fill="black")

    def _draw_hands(self, now):
        hour   = now.hour % 12
        minute = now.minute
        second = now.second

        # Hour hand
        hour_angle = math.radians((hour + minute / 60) * 30 - 90)
        self._draw_hand(hour_angle, RADIUS * 0.55, width=6, color="black")

        # Minute hand
        minute_angle = math.radians((minute + second / 60) * 6 - 90)
        self._draw_hand(minute_angle, RADIUS * 0.75, width=4, color="black")

        # Second hand
        second_angle = math.radians(second * 6 - 90)
        self._draw_hand(second_angle, RADIUS * 0.85, width=2, color="red")

        # Time text below center
        time_str = now.strftime("%H:%M:%S")
        self.canvas.create_text(CENTER, CENTER + RADIUS // 2,
                                 text=time_str, font=("Arial", 14))

    def _draw_hand(self, angle, length, width, color):
        x = CENTER + length * math.cos(angle)
        y = CENTER + length * math.sin(angle)
        self.canvas.create_line(CENTER, CENTER, x, y, width=width, fill=color,
                                 capstyle="round")


if __name__ == "__main__":
    ClockApp().mainloop()
