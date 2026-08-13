import turtle
import random
import math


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
    turtle.dot(6, color)


turtle.speed(0)
turtle.tracer(0)

# Rectangle centered at (-75, 0), width=100, height=100
rx, ry, rw, rh = -75, 0, 100, 100
drawRectangle("white", rx, ry, rw, rh)

# Draw rectangle border
turtle.penup()
turtle.goto(rx - rw / 2, ry - rh / 2)
turtle.pendown()
turtle.color("black")
for _ in range(2):
    turtle.forward(rw)
    turtle.left(90)
    turtle.forward(rh)
    turtle.left(90)

# 10 random points inside the rectangle
for _ in range(10):
    px = random.uniform(rx - rw / 2, rx + rw / 2)
    py = random.uniform(ry - rh / 2, ry + rh / 2)
    drawPoint(px, py, "red")

# Circle centered at (50, 0), radius=50
cx, cy, cr = 50, 0, 50
drawCircle("white", cx, cy, cr)

# Draw circle border
turtle.penup()
turtle.goto(cx, cy - cr)
turtle.pendown()
turtle.color("black")
turtle.circle(cr)

# 10 random points inside the circle
for _ in range(10):
    angle = random.uniform(0, 2 * math.pi)
    r = cr * math.sqrt(random.uniform(0, 1))
    px = cx + r * math.cos(angle)
    py = cy + r * math.sin(angle)
    drawPoint(px, py, "red")

turtle.update()
turtle.hideturtle()
turtle.done()
