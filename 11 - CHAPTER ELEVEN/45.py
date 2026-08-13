import tkinter as tk

WIDTH, HEIGHT = 420, 320
CX, CY = 210, 280   # canvas origin = math (0, 0)
XS, YS = 60, 25     # pixels per unit on x and y axes


def cv(mx, my):
    return CX + mx * XS, CY - my * YS


root = tk.Tk()
root.title("f(x) = x²")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

# Axes with arrowheads
canvas.create_line(*cv(-3.3, 0), *cv(3.3, 0), arrow=tk.LAST)
canvas.create_line(*cv(0, -0.3), *cv(0, 10), arrow=tk.LAST)
canvas.create_text(*cv(3.45, 0), text="x", font=("Arial", 10))
canvas.create_text(*cv(0.15, 10.3), text="y", font=("Arial", 10))

# x-axis tick marks and labels
for xi in range(-3, 4):
    cx, cy = cv(xi, 0)
    canvas.create_line(cx, cy - 3, cx, cy + 3)
    if xi != 0:
        canvas.create_text(cx, cy + 12, text=str(xi), font=("Arial", 9))
canvas.create_text(*cv(0.15, -0.4), text="0", font=("Arial", 9))

# y-axis tick marks and labels
for yi in range(1, 10):
    cx, cy = cv(0, yi)
    canvas.create_line(cx - 3, cy, cx + 3, cy)
    canvas.create_text(cx - 12, cy, text=str(yi), font=("Arial", 9))

# Plot f(x) = x²  (step 0.01 for a smooth curve)
points = []
x = -3.0
while x <= 3.0:
    points.append(cv(x, x * x))
    x += 0.01
canvas.create_line(points, smooth=False, fill="blue", width=2)

root.mainloop()
