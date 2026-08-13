import turtle

turtle.title("Drawing Shapes")
turtle.speed(0)
turtle.pensize(2)

SIDE = 50     # side length for every shape
Y_BASE = -60  # y-coordinate of all bottom edges (flat on the same line)

# For a regular n-gon with bottom edge horizontal using right turns:
#   initial heading = 180 - (360 / n)
#   turn right (360 / n) degrees after each side
#
# P0 x-positions are pre-computed so bounding boxes are
# centred on screen with 20 px gaps between shapes.
shapes = [
    (3, -241),   # triangle
    (4, -171),   # square
    (5,  -85),   # pentagon
    (6,   25),   # hexagon
    (8,  155),   # octagon
]

for n, px in shapes:
    turtle.penup()
    turtle.goto(px, Y_BASE)
    turtle.setheading(180 - 360 / n)   # e.g. 60° for triangle (as per hint)
    turtle.pendown()
    for _ in range(n):
        turtle.forward(SIDE)
        turtle.right(360 / n)

turtle.hideturtle()
turtle.done()
