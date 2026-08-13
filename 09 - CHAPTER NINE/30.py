import tkinter as tk

CANVAS_WIDTH  = 400
CANVAS_HEIGHT = 350

# Front face top-left corner, dimensions, and 3-D depth offset
FX, FY   = 80, 120   # front face top-left
FW, FH   = 200, 120  # front face width / height
DEPTH    = 60        # offset for the back face (right-up)


class Rectanguloid(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rectanguloid")
        self.resizable(False, False)

        canvas = tk.Canvas(self, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        canvas.pack()

        # Front face corners
        f1 = (FX,        FY)
        f2 = (FX + FW,   FY)
        f3 = (FX + FW,   FY + FH)
        f4 = (FX,        FY + FH)

        # Back face corners (offset by DEPTH right and up)
        dx, dy = DEPTH, -DEPTH
        b1 = (f1[0] + dx, f1[1] + dy)
        b2 = (f2[0] + dx, f2[1] + dy)
        b3 = (f3[0] + dx, f3[1] + dy)
        b4 = (f4[0] + dx, f4[1] + dy)

        # Back face (draw first so front overlaps)
        canvas.create_polygon(b1, b2, b3, b4, fill="#d0d0d0", outline="black")

        # Connecting edges (depth lines)
        for f, b in [(f1, b1), (f2, b2), (f3, b3), (f4, b4)]:
            canvas.create_line(f, b, fill="black", width=2)

        # Front face (on top)
        canvas.create_polygon(f1, f2, f3, f4, fill="#f0f0f0", outline="black", width=2)

        # Top face
        canvas.create_polygon(f1, b1, b2, f2, fill="#b8b8b8", outline="black", width=2)

        # Right side face
        canvas.create_polygon(f2, b2, b3, f3, fill="#c8c8c8", outline="black", width=2)


if __name__ == "__main__":
    Rectanguloid().mainloop()
