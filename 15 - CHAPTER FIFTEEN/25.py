import tkinter
import math

order = 4

def kochCurve(canvas, order, x1, y1, x2, y2):
    if order == 0:
        canvas.create_line(x1, y1, x2, y2)
    else:
        dx = (x2 - x1) / 3
        dy = (y2 - y1) / 3
        ax, ay = x1 + dx, y1 + dy
        bx, by = x2 - dx, y2 - dy
        # Outward equilateral triangle peak on the middle segment
        cx = (ax + bx) / 2 - (by - ay) * math.sqrt(3) / 2
        cy = (ay + by) / 2 + (bx - ax) * math.sqrt(3) / 2
        kochCurve(canvas, order - 1, x1, y1, ax, ay)
        kochCurve(canvas, order - 1, ax, ay, cx, cy)
        kochCurve(canvas, order - 1, cx, cy, bx, by)
        kochCurve(canvas, order - 1, bx, by, x2, y2)

def draw(event=None):
    canvas.delete("all")
    w = canvas.winfo_width()
    h = canvas.winfo_height()

    margin = 20
    side = min(w - 2 * margin, (h - 2 * margin) * math.sqrt(3) / 2)

    ccx = w / 2
    ccy = h / 2
    yb = ccy + side * math.sqrt(3) / 6   # base y (centroid 1/3 from base)
    yt = ccy - side * math.sqrt(3) / 3   # apex y (centroid 2/3 from apex)
    xl = ccx - side / 2
    xr = ccx + side / 2

    canvas.create_text(w / 2, 10, text=f"Order: {order}", anchor="n")
    # Clockwise traversal: bottom-left → bottom-right → top
    kochCurve(canvas, order, xl, yb, xr, yb)
    kochCurve(canvas, order, xr, yb, ccx, yt)
    kochCurve(canvas, order, ccx, yt, xl, yb)

def increaseOrder(event):
    global order
    order += 1
    draw()

def decreaseOrder(event):
    global order
    if order > 0:
        order -= 1
    draw()

window = tkinter.Tk()
window.title("Koch Snowflake")
canvas = tkinter.Canvas(window, width=600, height=620, bg="white")
canvas.pack(fill=tkinter.BOTH, expand=1)
canvas.bind("<Button-1>", increaseOrder)
canvas.bind("<Button-3>", decreaseOrder)
canvas.bind("<Configure>", draw)
window.mainloop()
