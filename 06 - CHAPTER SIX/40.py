import turtle
import random
import math

# Fill a rectangle
def drawRectangle(color="black", x=0, y=0, width=30, height=30):
    turtle.penup()
    turtle.goto(x - width / 2, y - height / 2)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(width)
        turtle.left(90)
        turtle.forward(height)
        turtle.left(90)
    turtle.end_fill()

# Fill a circle
def drawCircle(color="black", x=0, y=0, radius=50):
    turtle.penup()
    turtle.goto(x, y - radius)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()

def drawPoint(x, y, color="black"):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.dot(4, color)


turtle.speed(0)
turtle.tracer(0)  # turn off animation for speed

# Draw rectangle outline and random points inside
rx, ry, rw, rh = -150, 0, 200, 150
drawRectangle("lightyellow", rx, ry, rw, rh)
for _ in range(200):
    px = random.uniform(rx - rw / 2, rx + rw / 2)
    py = random.uniform(ry - rh / 2, ry + rh / 2)
    drawPoint(px, py, "blue")

# Draw circle outline and random points inside
cx, cy, cr = 150, 0, 100
drawCircle("lightyellow", cx, cy, cr)
for _ in range(200):
    angle = random.uniform(0, 2 * math.pi)
    r = cr * math.sqrt(random.uniform(0, 1))
    px = cx + r * math.cos(angle)
    py = cy + r * math.sin(angle)
    drawPoint(px, py, "red")

turtle.update()
turtle.hideturtle()
turtle.done()

