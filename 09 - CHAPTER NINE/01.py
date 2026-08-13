import tkinter as tk

BALL_SIZE = 30
PANEL_WIDTH = 400
PANEL_HEIGHT = 400
MOVE_STEP = 10


class BallPanel(tk.Canvas):
    def __init__(self, master):
        super().__init__(master, width=PANEL_WIDTH, height=PANEL_HEIGHT, bg="white")
        self.x = PANEL_WIDTH // 2 - BALL_SIZE // 2
        self.y = PANEL_HEIGHT // 2 - BALL_SIZE // 2
        self.ball = self.create_oval(
            self.x, self.y,
            self.x + BALL_SIZE, self.y + BALL_SIZE,
            fill="red", outline="black"
        )

    def move_left(self):
        if self.x - MOVE_STEP >= 0:
            self.x -= MOVE_STEP
        else:
            self.x = 0
        self._redraw()

    def move_right(self):
        if self.x + BALL_SIZE + MOVE_STEP <= PANEL_WIDTH:
            self.x += MOVE_STEP
        else:
            self.x = PANEL_WIDTH - BALL_SIZE
        self._redraw()

    def move_up(self):
        if self.y - MOVE_STEP >= 0:
            self.y -= MOVE_STEP
        else:
            self.y = 0
        self._redraw()

    def move_down(self):
        if self.y + BALL_SIZE + MOVE_STEP <= PANEL_HEIGHT:
            self.y += MOVE_STEP
        else:
            self.y = PANEL_HEIGHT - BALL_SIZE
        self._redraw()

    def _redraw(self):
        self.coords(self.ball, self.x, self.y, self.x + BALL_SIZE, self.y + BALL_SIZE)


class MoveBallApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Move the Ball")
        self.resizable(False, False)

        self.panel = BallPanel(self)
        self.panel.pack()

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=8)

        tk.Button(btn_frame, text="Left",  width=8, command=self.panel.move_left).grid(row=1, column=0, padx=4)
        tk.Button(btn_frame, text="Right", width=8, command=self.panel.move_right).grid(row=1, column=2, padx=4)
        tk.Button(btn_frame, text="Up",    width=8, command=self.panel.move_up).grid(row=0, column=1, pady=2)
        tk.Button(btn_frame, text="Down",  width=8, command=self.panel.move_down).grid(row=2, column=1, pady=2)

        self.bind("<Left>",  lambda e: self.panel.move_left())
        self.bind("<Right>", lambda e: self.panel.move_right())
        self.bind("<Up>",    lambda e: self.panel.move_up())
        self.bind("<Down>",  lambda e: self.panel.move_down())


if __name__ == "__main__":
    MoveBallApp().mainloop()
