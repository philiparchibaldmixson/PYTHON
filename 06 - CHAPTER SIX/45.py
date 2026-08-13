import turtle
import math


def drawPolygon(x=0, y=0, radius=50, numberOfSides=3):
    side = 2 * radius * math.sin(math.pi / numberOfSides)
    angle = 360 / numberOfSides

    # First vertex at the top of the bounding circle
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

# Row 1: triangle, square, pentagon
drawPolygon(-150,  75, 50, 3)
drawPolygon(   0,  75, 50, 4)
drawPolygon( 150,  75, 50, 5)

# Row 2: hexagon, heptagon, octagon
drawPolygon(-150, -75, 50, 6)
drawPolygon(   0, -75, 50, 7)
drawPolygon( 150, -75, 50, 8)

turtle.done()
