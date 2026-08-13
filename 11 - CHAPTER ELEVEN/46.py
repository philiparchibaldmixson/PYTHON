import tkinter as tk
import math

WIDTH, HEIGHT = 300, 300
CX, CY = WIDTH // 2, HEIGHT // 2
R = 120  # octagon circumradius

root = tk.Tk()
root.title("STOP Sign")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

# Octagon vertices rotated 22.5° so top and bottom sides are flat
vertices = [
    (CX + R * math.cos(math.pi / 8 + i * math.pi / 4),
     CY - R * math.sin(math.pi / 8 + i * math.pi / 4))
    for i in range(8)
]
flat = [coord for v in vertices for coord in v]

canvas.create_polygon(flat, fill="red", outline="white", width=4)
canvas.create_text(CX, CY, text="STOP", fill="white",
                   font=("Arial", 48, "bold"))

root.mainloop()
