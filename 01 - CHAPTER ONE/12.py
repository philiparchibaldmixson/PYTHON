import turtle

t = turtle.Turtle()
t.speed(0)

size = 100

positions = [
    (-size / 2, size / 2),
    (size / 2, size / 2),
    (-size / 2, -size / 2),
    (size / 2, -size / 2)  
]

def draw_square(x, y, side):
    t.penup()
    t.goto(x - side / 2, y - side / 2)
    t.pendown()
    for _ in range(4):
        t.forward(side)
        t.left(90)


for pos in positions:
    draw_square(pos[0], pos[1], size)

turtle.done()