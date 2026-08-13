import tkinter as tk

CANVAS_WIDTH = 400
CANVAS_HEIGHT = 300
MARGIN = 40


class GeometricFigureApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Select Geometric Figures")
        self.resizable(False, False)

        # Canvas
        self.canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()

        # Controls
        control_frame = tk.Frame(self)
        control_frame.pack(pady=8)

        self.shape_var = tk.StringVar(value="rectangle")
        self.filled_var = tk.BooleanVar(value=False)

        tk.Radiobutton(control_frame, text="Rectangle", variable=self.shape_var,
                       value="rectangle", command=self.draw).pack(side="left", padx=10)
        tk.Radiobutton(control_frame, text="Oval", variable=self.shape_var,
                       value="oval", command=self.draw).pack(side="left", padx=10)
        tk.Checkbutton(control_frame, text="Filled", variable=self.filled_var,
                       command=self.draw).pack(side="left", padx=10)

        self.draw()

    def draw(self):
        self.canvas.delete("all")
        fill_color = "black" if self.filled_var.get() else ""
        x0, y0 = MARGIN, MARGIN
        x1, y1 = CANVAS_WIDTH - MARGIN, CANVAS_HEIGHT - MARGIN

        if self.shape_var.get() == "rectangle":
            self.canvas.create_rectangle(x0, y0, x1, y1, outline="black", fill=fill_color)
        else:
            self.canvas.create_oval(x0, y0, x1, y1, outline="black", fill=fill_color)


if __name__ == "__main__":
    GeometricFigureApp().mainloop()
