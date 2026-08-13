import turtle
import random

turtle.speed(0)

# Draw the rectangle centered at (0, 0) with width 120, height 100
turtle.penup()
turtle.goto(-60, -50)
turtle.pendown()
for _ in range(2):
    turtle.forward(120)
    turtle.left(90)
    turtle.forward(100)
    turtle.left(90)

# Draw 10 random filled balls inside the rectangle
RADIUS = 5
colors = ["red", "blue", "green", "orange", "purple", "pink", "cyan", "magenta", "yellow", "brown"]

for i in range(10):
    x = random.uniform(-60 + RADIUS, 60 - RADIUS)
    y = random.uniform(-50 + RADIUS, 50 - RADIUS)

    turtle.penup()
    turtle.goto(x, y - RADIUS)
    turtle.pendown()
    turtle.fillcolor(colors[i])
    turtle.begin_fill()
    turtle.circle(RADIUS)
    turtle.end_fill()

turtle.hideturtle()
turtle.done()
