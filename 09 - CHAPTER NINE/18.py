import tkinter as tk

FLASH_INTERVAL = 500   # milliseconds


class FlashingText(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flashing Text")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=300, height=150, bg="white")
        canvas.pack()

        self.text_id = canvas.create_text(
            150, 75,
            text="Welcome",
            font=("Arial", 28, "bold"),
            fill="red"
        )
        self.canvas = canvas
        self.visible = True

        self._flash()

    def _flash(self):
        self.visible = not self.visible
        state = "normal" if self.visible else "hidden"
        self.canvas.itemconfig(self.text_id, state=state)
        self.after(FLASH_INTERVAL, self._flash)


if __name__ == "__main__":
    FlashingText().mainloop()
