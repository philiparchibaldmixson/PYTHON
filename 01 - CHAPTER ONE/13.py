import turtle

t = turtle.Turtle()
t.speed(0)

s = 50  # size of one "cell"

# 12 vertices of a cross centered at the origin, drawn clockwise
vertices = [
    (-s/2,  3*s/2),
    ( s/2,  3*s/2),
    ( s/2,   s/2),
    (3*s/2,  s/2),
    (3*s/2, -s/2),
    ( s/2,  -s/2),
    ( s/2, -3*s/2),
    (-s/2, -3*s/2),
    (-s/2,  -s/2),
    (-3*s/2, -s/2),
    (-3*s/2,  s/2),
    (-s/2,   s/2),
]

t.penup()
t.goto(vertices[0])
t.pendown()

for x, y in vertices[1:]:
    t.goto(x, y)

t.goto(vertices[0])  # close the shape

turtle.done()