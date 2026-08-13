import tkinter as tk


# ── Program 1: display position on click ─────────────────────────────────────
class ClickPosition(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Mouse Position on Click")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=320, height=200, bg="white")
        self.canvas.pack()

        self.label = self.canvas.create_text(
            160, 100, text="Click anywhere", font=("Arial", 13), fill="black"
        )

        self.canvas.bind("<Button-1>", self._on_click)

    def _on_click(self, event):
        self.canvas.itemconfig(
            self.label, text=f"Mouse clicked at ({event.x}, {event.y})"
        )


# ── Program 2: display position while pressed, clear on release ───────────────
class PressPosition(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Mouse Position While Pressed")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=320, height=200, bg="white")
        self.canvas.pack()

        self.label = self.canvas.create_text(
            160, 100, text="Press and hold the mouse", font=("Arial", 13), fill="black"
        )

        self.canvas.bind("<ButtonPress-1>",   self._on_press)
        self.canvas.bind("<B1-Motion>",        self._on_press)
        self.canvas.bind("<ButtonRelease-1>",  self._on_release)

    def _on_press(self, event):
        self.canvas.itemconfig(
            self.label, text=f"Mouse at ({event.x}, {event.y})"
        )

    def _on_release(self, event):
        self.canvas.itemconfig(self.label, text="Press and hold the mouse")


# ── Main ──────────────────────────────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.withdraw()          # hide the root window
        ClickPosition(self)
        PressPosition(self)
        self.mainloop()


if __name__ == "__main__":
    App()
