import tkinter as tk

RADIUS = 10
WIDTH, HEIGHT = 500, 450

points = []


def redraw():
    canvas.delete("all")
    if len(points) >= 2:
        min_x = min(p[0] for p in points) - RADIUS
        min_y = min(p[1] for p in points) - RADIUS
        max_x = max(p[0] for p in points) + RADIUS
        max_y = max(p[1] for p in points) + RADIUS
        canvas.create_rectangle(min_x, min_y, max_x, max_y,
                                outline="black", width=2, dash=(4, 4))
    for x, y in points:
        canvas.create_oval(x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS,
                           fill="red", outline="black")
    status.config(text=f"{len(points)} point(s)")


def onClick(event):
    x, y = event.x, event.y
    # check if clicking on an existing point to remove it
    for i, (px, py) in enumerate(points):
        if (x - px) ** 2 + (y - py) ** 2 <= RADIUS ** 2:
            points.pop(i)
            redraw()
            return
    # otherwise add a new point
    points.append([x, y])
    redraw()


root = tk.Tk()
root.title("Bounding Rectangle")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white",
                   cursor="crosshair", relief="sunken", bd=2)
canvas.pack(padx=10, pady=10)
canvas.bind("<Button-1>", onClick)

status = tk.Label(root, text="0 point(s) — click to add, click a point to remove",
                  font=("Arial", 10))
status.pack(pady=(0, 8))

root.mainloop()
