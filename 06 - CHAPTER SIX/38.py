import turtle

def drawLine(x1, y1, x2, y2, color="black", size=1):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.pensize(size)
    turtle.goto(x2, y2)


drawLine(-100, 0, 100, 0)           # horizontal black line
drawLine(0, -100, 0, 100, "red", 3) # vertical red thick line
drawLine(-50, -50, 50, 50, "blue", 2)

turtle.hideturtle()
turtle.done()
