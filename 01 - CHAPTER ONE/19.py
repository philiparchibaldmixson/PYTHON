import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

points = [
    ( 40, -69.28),
    (-40, -69.28),
    (-80,   -9.8),
    (-40,     69),
    ( 40,     69),
    ( 80,      0),
]

t.penup()
t.goto(points[0])
t.pendown()

for x, y in points[1:]:
    t.goto(x, y)

t.goto(points[0])  # close the polygon

turtle.done()