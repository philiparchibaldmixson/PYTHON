import tkinter

order = 0

def sierpinski(canvas, order, p1, p2, p3):
    drawTriangle(canvas, p1, p2, p3)
    if order > 0:
        mid1 = midpoint(p1, p2)
        mid2 = midpoint(p2, p3)
        mid3 = midpoint(p1, p3)
        sierpinski(canvas, order - 1, p1, mid1, mid3)
        sierpinski(canvas, order - 1, mid1, p2, mid2)
        sierpinski(canvas, order - 1, mid3, mid2, p3)

def drawTriangle(canvas, p1, p2, p3):
    canvas.create_polygon(p1[0], p1[1], p2[0], p2[1], p3[0], p3[1],
                          outline="black", fill="")

def midpoint(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

def draw(event=None):
    canvas.delete("all")
    w, h = canvas.winfo_width(), canvas.winfo_height()
    p1 = (w / 2, 10)
    p2 = (10, h - 10)
    p3 = (w - 10, h - 10)
    canvas.create_text(w / 2, 20, text=f"Order: {order}", anchor="n")
    sierpinski(canvas, order, p1, p2, p3)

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
window.title("Sierpinski Triangle")
canvas = tkinter.Canvas(window, width=600, height=600)
canvas.pack(fill=tkinter.BOTH, expand=1)

canvas.bind("<Button-1>", increaseOrder)
canvas.bind("<Button-3>", decreaseOrder)
canvas.bind("<Configure>", draw)

window.mainloop()
