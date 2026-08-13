import tkinter
import math

order = 8

def drawTree(canvas, x, y, angle, length, order):
    if order == 0:
        return
    x2 = x + length * math.sin(math.radians(angle))
    y2 = y - length * math.cos(math.radians(angle))
    canvas.create_line(x, y, x2, y2, width=max(1, order // 2))
    drawTree(canvas, x2, y2, angle - 30, length * 0.65, order - 1)
    drawTree(canvas, x2, y2, angle + 30, length * 0.65, order - 1)

def draw(event=None):
    canvas.delete("all")
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    canvas.create_text(w / 2, 10, text=f"Order: {order}", anchor="n")
    drawTree(canvas, w / 2, h - 20, 0, h * 0.25, order)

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
window.title("Recursive Tree")
canvas = tkinter.Canvas(window, width=600, height=600, bg="white")
canvas.pack(fill=tkinter.BOTH, expand=1)
canvas.bind("<Button-1>", increaseOrder)
canvas.bind("<Button-3>", decreaseOrder)
canvas.bind("<Configure>", draw)
window.mainloop()
