import tkinter as tk
import math

WIDTH, HEIGHT = 420, 220
CX, CY = WIDTH // 2, HEIGHT // 2


def cv(mx, my):
    return CX + mx, CY - my


root = tk.Tk()
root.title("Sine and Cosine Functions")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

# Axes
canvas.create_line(*cv(-190, 0), *cv(190, 0), arrow=tk.LAST)
canvas.create_line(*cv(0, -80), *cv(0, 80), arrow=tk.LAST)
canvas.create_text(*cv(195, 0), text="x")
canvas.create_text(*cv(0, 88), text="y")

# Tick marks and labels
for label, mx in [("-2\u03c0", -100), ("-\u03c0", -50), ("\u03c0", 50), ("2\u03c0", 100)]:
    cx, cy = cv(mx, 0)
    canvas.create_line(cx, cy - 3, cx, cy + 3)
    canvas.create_text(cx, cy + 12, text=label, font=("Arial", 9))
canvas.create_text(*cv(6, -12), text="0", font=("Arial", 9))

# Sine curve (blue)
sine_pts = [cv(x, 50 * math.sin((x / 100.0) * 2 * math.pi)) for x in range(-175, 176)]
canvas.create_line(sine_pts, smooth=True, fill="blue")

# Cosine curve (red)
cos_pts = [cv(x, 50 * math.cos((x / 100.0) * 2 * math.pi)) for x in range(-175, 176)]
canvas.create_line(cos_pts, smooth=True, fill="red")

# Legend
canvas.create_line(10, 15, 30, 15, fill="blue")
canvas.create_text(55, 15, text="y = sin(x)", fill="blue", font=("Arial", 9))
canvas.create_line(10, 30, 30, 30, fill="red")
canvas.create_text(56, 30, text="y = cos(x)", fill="red", font=("Arial", 9))

root.mainloop()
