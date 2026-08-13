import tkinter as tk
import random

TRACK_W = 500
TRACK_H = 56
CAR_W   = 60
FINISH_X = TRACK_W - 15


class CarCanvas(tk.Canvas):
    """One racing lane with a single car."""

    def __init__(self, master, color, **kwargs):
        super().__init__(master, width=TRACK_W, height=TRACK_H,
                         bg='#d0e8a0', highlightthickness=1,
                         highlightbackground='gray', **kwargs)
        self.color = color
        self.x = 10
        self.speed = 0
        self._draw()

    def _draw(self):
        self.delete('all')
        # finish line
        self.create_line(FINISH_X, 0, FINISH_X, TRACK_H,
                         fill='black', width=2, dash=(5, 3))
        x = self.x
        # roof
        self.create_rectangle(x + 12, 6, x + 48, 18,
                               fill=self.color, outline='black')
        # windows
        self.create_rectangle(x + 14, 7, x + 46, 17,
                               fill='lightblue', outline='')
        # body
        self.create_rectangle(x, 18, x + CAR_W, 38,
                               fill=self.color, outline='black')
        # wheels
        for wx in (x + 9, x + 43):
            self.create_oval(wx, 34, wx + 14, 48,
                             fill='#222', outline='gray')
            self.create_oval(wx + 4, 38, wx + 10, 44,
                             fill='#888', outline='')

    def reset(self, speed):
        self.x = 10
        self.speed = speed
        self._draw()

    def step(self):
        """Advance the car one frame; returns True when the finish line is crossed."""
        if self.x + CAR_W < FINISH_X:
            self.x += self.speed
            self._draw()
            return False
        return True


class RaceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Four Cars Racing")
        self.resizable(False, False)

        colors = ('red', 'blue', 'orange', 'purple')
        self.cars = []
        for color in colors:
            car = CarCanvas(self, color)
            car.pack(padx=8, pady=3)
            self.cars.append(car)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=4)
        tk.Button(btn_frame, text="Start", width=10,
                  command=self._start).pack(side='left', padx=6)
        tk.Button(btn_frame, text="Stop", width=10,
                  command=self._stop).pack(side='left', padx=6)

        self.status = tk.Label(self, text="Press Start to race!",
                               font=('Arial', 12))
        self.status.pack(pady=(0, 6))

        self._running = False

    def _start(self):
        if self._running:
            return
        for car in self.cars:
            car.reset(random.uniform(1.5, 5.0))
        self.status.config(text="Racing...")
        self._running = True
        self._animate()

    def _stop(self):
        self._running = False
        self.status.config(text="Stopped.")

    def _animate(self):
        if not self._running:
            return
        for car in self.cars:
            if car.step():
                self._running = False
                self.status.config(
                    text=f"The {car.color.capitalize()} car wins!")
                return
        self.after(16, self._animate)


RaceApp().mainloop()
