import tkinter as tk

LIGHT_COLORS = [
    ("Red",    "red",    "darkred"),
    ("Yellow", "yellow", "olive"),
    ("Green",  "green",  "darkgreen"),
]
BULB_RADIUS = 40
PADDING     = 20
CANVAS_W    = 120
CANVAS_H    = len(LIGHT_COLORS) * (BULB_RADIUS * 2 + PADDING) + PADDING


class TrafficLight(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Traffic Light")
        self.resizable(False, False)

        # Housing
        housing = tk.Frame(self, bg="black", padx=10, pady=10)
        housing.pack(padx=20, pady=(20, 8))

        self.canvas = tk.Canvas(housing, width=CANVAS_W, height=CANVAS_H, bg="black",
                                highlightthickness=0)
        self.canvas.pack()

        # Draw bulbs
        self.bulbs = []
        for i, (_, on_color, off_color) in enumerate(LIGHT_COLORS):
            cx = CANVAS_W // 2
            cy = PADDING + BULB_RADIUS + i * (BULB_RADIUS * 2 + PADDING)
            bulb = self.canvas.create_oval(
                cx - BULB_RADIUS, cy - BULB_RADIUS,
                cx + BULB_RADIUS, cy + BULB_RADIUS,
                fill=off_color, outline="gray", width=2
            )
            self.bulbs.append(bulb)

        # Radio buttons
        radio_frame = tk.Frame(self)
        radio_frame.pack(pady=(0, 16))

        self.selection = tk.StringVar(value="none")

        for label, on_color, _ in LIGHT_COLORS:
            tk.Radiobutton(
                radio_frame, text=label,
                variable=self.selection, value=label,
                command=self._update_light
            ).pack(side="left", padx=10)

    def _update_light(self):
        selected = self.selection.get()
        for i, (label, on_color, off_color) in enumerate(LIGHT_COLORS):
            color = on_color if label == selected else off_color
            self.canvas.itemconfig(self.bulbs[i], fill=color)


if __name__ == "__main__":
    TrafficLight().mainloop()
