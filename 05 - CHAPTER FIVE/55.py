import turtle

turtle.speed(0)
turtle.hideturtle()

CELL = 30
COLS = 8
ROWS = 8
startX = -COLS * CELL / 2
startY = -ROWS * CELL / 2

for row in range(ROWS):
    for col in range(COLS):
        x = startX + col * CELL
        y = startY + row * CELL

        turtle.penup()
        turtle.goto(x, y)
        turtle.pendown()

        if (row + col) % 2 == 0:
            turtle.fillcolor("black")
        else:
            turtle.fillcolor("white")

        turtle.begin_fill()
        for _ in range(4):
            turtle.forward(CELL)
            turtle.left(90)
        turtle.end_fill()

turtle.done()
