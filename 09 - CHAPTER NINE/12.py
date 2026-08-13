import tkinter as tk

MESSAGES = ["Programming is fun", "It is fun to program"]


class AlternateMessages(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Alternate Messages")
        self.resizable(False, False)

        self.index = 0

        self.canvas = tk.Canvas(self, width=360, height=160, bg="white")
        self.canvas.pack()

        self.text_id = self.canvas.create_text(
            180, 80,
            text=MESSAGES[self.index],
            font=("Arial", 18, "bold"),
            fill="blue"
        )

        self.canvas.bind("<Button-1>", self._toggle)

    def _toggle(self, event):
        self.index = 1 - self.index
        self.canvas.itemconfig(self.text_id, text=MESSAGES[self.index])


if __name__ == "__main__":
    AlternateMessages().mainloop()
