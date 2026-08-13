import tkinter as tk
from tkinter import font as tkfont


class TriangularNumbers(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Triangular Pattern")

        self.canvas = tk.Canvas(self, bg="white")
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<Configure>", self._on_resize)

    def _on_resize(self, event):
        self.canvas.delete("all")

        f = tkfont.Font(family="Courier", size=12)
        line_height = f.metrics("linespace") + 4
        rows = max(1, event.height // line_height)

        cx = event.width / 2

        for i in range(1, rows + 1):
            text = " ".join(str(n) for n in range(1, i + 1))
            y = (i - 1) * line_height + line_height / 2
            self.canvas.create_text(cx, y, text=text, font=f, anchor="n",
                                    justify="center")


if __name__ == "__main__":
    app = TriangularNumbers()
    app.geometry("500x400")
    app.mainloop()
