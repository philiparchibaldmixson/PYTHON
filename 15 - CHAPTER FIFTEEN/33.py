import tkinter as tk

def hilbert(order, x0, y0, xi, xj, yi, yj, points):
    if order == 0:
        cx = x0 + (xi + yi) / 2
        cy = y0 + (xj + yj) / 2
        points.append((cx, cy))
        return
    hilbert(order - 1, x0,          y0,          yi/2,  yj/2,  xi/2,  xj/2,  points)
    hilbert(order - 1, x0 + xi/2,   y0 + xj/2,  xi/2,  xj/2,  yi/2,  yj/2,  points)
    hilbert(order - 1, x0 + xi/2 + yi/2, y0 + xj/2 + yj/2, xi/2, xj/2, yi/2, yj/2, points)
    hilbert(order - 1, x0 + xi/2 + yi, y0 + xj/2 + yj, -yi/2, -yj/2, -xi/2, -xj/2, points)

def draw(event=None):
    try:
        order = int(order_var.get())
        if order < 1:
            raise ValueError
    except ValueError:
        return

    canvas.delete("all")
    margin = 20
    size = min(canvas.winfo_width(), canvas.winfo_height()) - 2 * margin

    points = []
    hilbert(order, margin, margin, size, 0, 0, size, points)

    flat = [coord for p in points for coord in p]
    canvas.create_line(flat, fill="blue", width=1)

root = tk.Tk()
root.title("Hilbert Curve")

frame = tk.Frame(root)
frame.pack(side=tk.TOP, pady=5)

tk.Label(frame, text="Order:").pack(side=tk.LEFT)
order_var = tk.StringVar(value="3")
entry = tk.Entry(frame, textvariable=order_var, width=5)
entry.pack(side=tk.LEFT)
tk.Button(frame, text="Draw", command=draw).pack(side=tk.LEFT, padx=5)

canvas = tk.Canvas(root, width=600, height=600, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

root.after(100, draw)
root.mainloop()
