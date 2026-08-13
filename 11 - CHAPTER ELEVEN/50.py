import tkinter as tk
import math

RADIUS = 5
WIDTH, HEIGHT = 500, 450

points = []
nearest = [None, None]   # indices of the current nearest pair
min_dist = float('inf')


def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


def redraw():
    canvas.delete("all")
    # Draw connecting line for nearest pair
    if nearest[0] is not None and nearest[1] is not None:
        p1, p2 = points[nearest[0]], points[nearest[1]]
        canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="blue", width=2)
    # Draw all points
    for i, (x, y) in enumerate(points):
        color = "red" if i in nearest else "black"
        canvas.create_oval(x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS,
                           fill=color, outline=color)
    status.config(text=f"{len(points)} point(s)"
                  + (f" — nearest distance: {min_dist:.2f}" if len(points) >= 2 else ""))


def onClick(event):
    global min_dist
    new = [event.x, event.y]
    # Incremental update: only compare new point against existing points
    for i, t in enumerate(points):
        d = distance(new, t)
        if d < min_dist:
            min_dist = d
            nearest[0] = len(points)
            nearest[1] = i
    points.append(new)
    redraw()


root = tk.Tk()
root.title("Nearest Points (Incremental)")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white",
                   cursor="crosshair", relief="sunken", bd=2)
canvas.pack(padx=10, pady=10)
canvas.bind("<Button-1>", onClick)

status = tk.Label(root, text="0 point(s) — click to add points", font=("Arial", 10))
status.pack(pady=(0, 8))

root.mainloop()
