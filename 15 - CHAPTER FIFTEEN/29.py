import tkinter

order = 4

def drawH(canvas, x, y, size, order):
    half = size / 2
    canvas.create_line(x - half, y - half, x - half, y + half)  # left vertical
    canvas.create_line(x + half, y - half, x + half, y + half)  # right vertical
    canvas.create_line(x - half, y,         x + half, y)         # crossbar

    if order > 0:
        drawH(canvas, x - half, y - half, half, order - 1)  # top-left endpoint
        drawH(canvas, x - half, y + half, half, order - 1)  # bottom-left endpoint
        drawH(canvas, x + half, y - half, half, order - 1)  # top-right endpoint
        drawH(canvas, x + half, y + half, half, order - 1)  # bottom-right endpoint

def draw(event=None):
    canvas.delete("all")
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    canvas.create_text(w / 2, 10, text=f"Order: {order}", anchor="n")
    # size * sum(1/2^k) for k=0..order approaches size, so 0.45 leaves margin
    size = min(w, h) * 0.45
    drawH(canvas, w / 2, h / 2, size, order)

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
window.title("H-Tree Fractal")
canvas = tkinter.Canvas(window, width=600, height=600, bg="white")
canvas.pack(fill=tkinter.BOTH, expand=1)
canvas.bind("<Button-1>", increaseOrder)
canvas.bind("<Button-3>", decreaseOrder)
canvas.bind("<Configure>", draw)
window.mainloop()
