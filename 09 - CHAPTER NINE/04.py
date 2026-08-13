import tkinter as tk

CANVAS_WIDTH = 400
CANVAS_HEIGHT = 300
NUM_RECTANGLES = 20


class ConcentricRectangles(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Display Rectangles")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        canvas.pack()

        gap_x = CANVAS_WIDTH // (2 * NUM_RECTANGLES)
        gap_y = CANVAS_HEIGHT // (2 * NUM_RECTANGLES)

        for i in range(NUM_RECTANGLES):
            x0 = i * gap_x
            y0 = i * gap_y
            x1 = CANVAS_WIDTH - i * gap_x
            y1 = CANVAS_HEIGHT - i * gap_y
            canvas.create_rectangle(x0, y0, x1, y1, outline="black")


if __name__ == "__main__":
    ConcentricRectangles().mainloop()
