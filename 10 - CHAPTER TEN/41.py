import tkinter

RADIUS = 40
WIDTH, HEIGHT = 500, 300
COLORS = ["red", "blue", "green", "orange", "purple"]

# [cx, cy] for each circle
circles = [
    [80, 150], [180, 150], [280, 150], [380, 150], [460, 80]
]

dragging = [None]   # index of circle being dragged
offset = [0, 0]     # mouse offset from circle center

window = tkinter.Tk()
window.title("Draggable Circles")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

ovals = []

def draw_all():
    canvas.delete("all")
    for i, (cx, cy) in enumerate(circles):
        ov = canvas.create_oval(cx - RADIUS, cy - RADIUS,
                                cx + RADIUS, cy + RADIUS,
                                fill=COLORS[i], outline="black")
        ovals.append(ov)

def on_press(event):
    for i, (cx, cy) in enumerate(circles):
        if (event.x - cx) ** 2 + (event.y - cy) ** 2 <= RADIUS ** 2:
            dragging[0] = i
            offset[0] = event.x - cx
            offset[1] = event.y - cy
            return

def on_drag(event):
    i = dragging[0]
    if i is None:
        return
    circles[i][0] = event.x - offset[0]
    circles[i][1] = event.y - offset[1]
    ovals.clear()
    draw_all()

def on_release(event):
    dragging[0] = None

canvas.bind("<ButtonPress-1>", on_press)
canvas.bind("<B1-Motion>", on_drag)
canvas.bind("<ButtonRelease-1>", on_release)

draw_all()
window.mainloop()
