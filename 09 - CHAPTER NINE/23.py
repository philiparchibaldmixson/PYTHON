import tkinter as tk

COLORS  = ["red", "yellow", "white", "gray", "green"]
STEP    = 15
CANVAS_WIDTH  = 480
CANVAS_HEIGHT = 120


class TextColorMover(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Buttons and Radio Buttons")
        self.resizable(False, False)

        # ── Canvas ───────────────────────────────────────────────────────────
        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT,
                                bg="white", relief="sunken", bd=2)
        self.canvas.pack(padx=10, pady=(10, 4))

        self.tx = CANVAS_WIDTH // 2
        self.ty = CANVAS_HEIGHT // 2
        self.bg_color = "white"

        self.bg_rect = self.canvas.create_rectangle(0, 0, 0, 0, outline="")
        self.text_id = self.canvas.create_text(
            self.tx, self.ty,
            text="Welcome to Python",
            font=("Arial", 16, "bold"),
            fill="black"
        )
        self._update_bg()

        # ── Controls frame ───────────────────────────────────────────────────
        ctrl = tk.Frame(self)
        ctrl.pack(padx=10, pady=4, fill="x")

        # Move buttons
        btn_frame = tk.Frame(ctrl)
        btn_frame.pack(side="left", padx=(0, 20))
        tk.Button(btn_frame, text="<=", width=4,
                  command=self._move_left).pack(side="left", padx=2)
        tk.Button(btn_frame, text="=>", width=4,
                  command=self._move_right).pack(side="left", padx=2)

        # Radio buttons for background color
        self.color_var = tk.StringVar(value="white")
        for color in COLORS:
            tk.Radiobutton(ctrl, text=color.capitalize(),
                           variable=self.color_var, value=color,
                           command=self._change_color).pack(side="left", padx=4)

    # ── Helpers ──────────────────────────────────────────────────────────────
    def _update_bg(self):
        bbox = self.canvas.bbox(self.text_id)
        if bbox:
            pad = 4
            self.canvas.coords(self.bg_rect,
                                bbox[0] - pad, bbox[1] - pad,
                                bbox[2] + pad, bbox[3] + pad)
        self.canvas.itemconfig(self.bg_rect, fill=self.bg_color)
        self.canvas.tag_lower(self.bg_rect, self.text_id)

    def _move_left(self):
        nx = max(0, self.tx - STEP)
        self.canvas.move(self.text_id, nx - self.tx, 0)
        self.tx = nx
        self._update_bg()

    def _move_right(self):
        nx = min(CANVAS_WIDTH, self.tx + STEP)
        self.canvas.move(self.text_id, nx - self.tx, 0)
        self.tx = nx
        self._update_bg()

    def _change_color(self):
        self.bg_color = self.color_var.get()
        self._update_bg()


if __name__ == "__main__":
    TextColorMover().mainloop()
