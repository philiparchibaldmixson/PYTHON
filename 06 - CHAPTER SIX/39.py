import turtle
import math

def drawLine(x1, y1, x2, y2, color="black", size=1):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.pensize(size)
    turtle.goto(x2, y2)


# Compute the 5 vertices of a star (points of a regular pentagon)
radius = 150
points = []
for i in range(5):
    angle = math.radians(90 + i * 72)  # start from top
    x = radius * math.cos(angle)
    y = radius * math.sin(angle)
    points.append((x, y))

# Draw the star by connecting every other vertex: 0->2->4->1->3->0
order = [0, 2, 4, 1, 3, 0]
for i in range(len(order) - 1):
    x1, y1 = points[order[i]]
    x2, y2 = points[order[i + 1]]
    drawLine(x1, y1, x2, y2, "red", 2)

turtle.hideturtle()
turtle.done()

