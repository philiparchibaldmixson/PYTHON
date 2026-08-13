import tkinter as tk


class CoinCell(tk.Label):
    def __init__(self, master, **kwargs):
        super().__init__(master, text="H", width=4, height=2,
                         font=("Arial", 20, "bold"), relief="raised",
                         bg="lightyellow", **kwargs)
        self.bind("<Button-1>", self._flip)

    def _flip(self, event=None):
        self["text"] = "T" if self["text"] == "H" else "H"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flip Coins")

        for row in range(3):
            for col in range(3):
                CoinCell(self).grid(row=row, column=col, padx=4, pady=4)


if __name__ == "__main__":
    App().mainloop()
