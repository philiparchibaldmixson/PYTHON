import turtle
import math

t = turtle.Turtle()
t.speed(0)

side = 150
h = side * math.sqrt(3) / 2

# Triangle pointing UP
up = [
    (0,           2 * h / 3),
    ( side / 2,  -h / 3),
    (-side / 2,  -h / 3),
]

# Triangle pointing DOWN
down = [
    (0,          -2 * h / 3),
    (-side / 2,   h / 3),
    ( side / 2,   h / 3),
]

def draw_triangle(vertices):
    t.penup()
    t.goto(vertices[0])
    t.pendown()
    for x, y in vertices[1:]:
        t.goto(x, y)
    t.goto(vertices[0])

draw_triangle(up)
draw_triangle(down)

turtle.done()