import turtle
import math


def drawPolygon(x=0, y=0, radius=50, numberOfSides=3):
    side = 2 * radius * math.sin(math.pi / numberOfSides)
    angle = 360 / numberOfSides

    turtle.penup()
    turtle.goto(x, y + radius)
    turtle.setheading(-180 / numberOfSides)
    turtle.pendown()

    for _ in range(numberOfSides):
        turtle.forward(side)
        turtle.right(angle)

    turtle.penup()


turtle.speed(2)
turtle.hideturtle()

n = 6
radius = 100

# Compute the 6 vertices (first vertex at top)
vertices = [
    (radius * math.cos(math.radians(90 + i * 360 / n)),
     radius * math.sin(math.radians(90 + i * 360 / n)))
    for i in range(n)
]

# Draw the hexagon outline
drawPolygon(0, 0, radius, n)

# Connect every pair of vertices
for i in range(n):
    for j in range(i + 1, n):
        turtle.penup()
        turtle.goto(vertices[i])
        turtle.pendown()
        turtle.goto(vertices[j])

turtle.penup()
turtle.done()
