import turtle
import math

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

R = 100  # circumradius

# 5 outer vertices starting from the top, spaced 72° apart
angles = [90 - 72 * i for i in range(5)]
vertices = [
    (R * math.cos(math.radians(a)), R * math.sin(math.radians(a)))
    for a in angles
]

# Connect every other vertex to form the star: 0 → 2 → 4 → 1 → 3 → 0
order = [0, 2, 4, 1, 3, 0]

t.penup()
t.goto(vertices[order[0]])
t.pendown()
for i in order[1:]:
    t.goto(vertices[i])

turtle.done()