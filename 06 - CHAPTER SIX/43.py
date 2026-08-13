import turtle
import math


def drawPoint(x, y, color="black"):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.dot(2, color)


turtle.speed(0)
turtle.tracer(0)
turtle.hideturtle()

# Draw x-axis
turtle.penup()
turtle.goto(-200, 0)
turtle.pendown()
turtle.goto(200, 0)

# Draw y-axis
turtle.penup()
turtle.goto(0, -75)
turtle.pendown()
turtle.goto(0, 75)

# Axis labels
turtle.penup()
turtle.goto(-100, -15)
turtle.write("-2\u03c0", font=("Arial", 11, "normal"))

turtle.goto(0, -15)
turtle.write("0", font=("Arial", 11, "normal"))

turtle.goto(100, -15)
turtle.write("2\u03c0", font=("Arial", 11, "normal"))

turtle.goto(5, 55)
turtle.write("1", font=("Arial", 11, "normal"))

turtle.goto(5, -62)
turtle.write("-1", font=("Arial", 11, "normal"))

# Plot sine curve in red and cosine curve in blue using drawPoint
for x in range(-175, 176):
    drawPoint(x, 50 * math.sin((x / 100) * 2 * math.pi), "red")
    drawPoint(x, 50 * math.cos((x / 100) * 2 * math.pi), "blue")

turtle.update()
turtle.done()
