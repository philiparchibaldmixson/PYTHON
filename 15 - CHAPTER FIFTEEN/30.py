import turtle

def drawH(x, y, size, order):
    half = size / 2

    turtle.penup()
    turtle.goto(x - half, y - half)
    turtle.pendown()
    turtle.goto(x - half, y + half)   # left vertical

    turtle.penup()
    turtle.goto(x + half, y - half)
    turtle.pendown()
    turtle.goto(x + half, y + half)   # right vertical

    turtle.penup()
    turtle.goto(x - half, y)
    turtle.pendown()
    turtle.goto(x + half, y)          # crossbar

    if order > 0:
        drawH(x - half, y - half, half, order - 1)
        drawH(x - half, y + half, half, order - 1)
        drawH(x + half, y - half, half, order - 1)
        drawH(x + half, y + half, half, order - 1)

order = int(input("Enter the order: "))

turtle.title("H-Tree Fractal")
turtle.speed(0)
turtle.hideturtle()
drawH(0, 0, 200, order)
turtle.done()
