import turtle
import math

def kochCurve(order, length):
    if order == 0:
        turtle.forward(length)
    else:
        kochCurve(order - 1, length / 3)
        turtle.right(60)
        kochCurve(order - 1, length / 3)
        turtle.left(120)
        kochCurve(order - 1, length / 3)
        turtle.right(60)
        kochCurve(order - 1, length / 3)

order = int(input("Enter the order: "))
size = 400

turtle.title("Koch Snowflake")
turtle.speed(0)
turtle.penup()
# Start at bottom-left; centroid centered at origin
turtle.goto(-size / 2, -size * math.sqrt(3) / 6)
turtle.setheading(0)
turtle.pendown()

# CCW traversal with right-turn bumps = outward snowflake
for _ in range(3):
    kochCurve(order, size)
    turtle.left(120)

turtle.hideturtle()
turtle.done()
