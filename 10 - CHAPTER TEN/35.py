import tkinter

WIDTH, HEIGHT = 400, 300
RADIUS = 20

x, y = RADIUS, RADIUS
dx, dy = 3, 3
delay = 20  # milliseconds between frames

window = tkinter.Tk()
window.title("Bouncing Ball")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

ball = canvas.create_oval(x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS,
                          fill="green")

def animate():
    global x, y, dx, dy
    x += dx
    y += dy
    if x - RADIUS <= 0 or x + RADIUS >= WIDTH:
        dx = -dx
    if y - RADIUS <= 0 or y + RADIUS >= HEIGHT:
        dy = -dy
    canvas.coords(ball, x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS)
    window.after(delay, animate)

def faster():
    global delay
    if delay > 5:
        delay -= 5

def slower():
    global delay
    delay += 5

frame = tkinter.Frame(window)
frame.pack()
tkinter.Button(frame, text="Faster", command=faster).pack(side=tkinter.LEFT)
tkinter.Button(frame, text="Slower", command=slower).pack(side=tkinter.LEFT)

animate()
window.mainloop()
