import turtle
import math

t = turtle.Turtle()
t.speed(0)

side = 150
h = side * math.sqrt(3) / 2  # height of equilateral triangle

# Vertices centered at origin (centroid at 0,0)
vertices = [
    (0,          2 * h / 3),   # top
    ( side / 2, -h / 3),       # bottom-right
    (-side / 2, -h / 3),       # bottom-left
]

t.penup()
t.goto(vertices[0])
t.pendown()

for x, y in vertices[1:]:
    t.goto(x, y)

t.goto(vertices[0])  # close the shape

turtle.done()