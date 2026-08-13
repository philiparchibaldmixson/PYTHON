import turtle

def drawLine(p1, p2):
    turtle.penup()
    turtle.goto(p1[0], p1[1])
    turtle.pendown()
    turtle.goto(p2[0], p2[1])

drawLine([-100, -50], [100, 50])
drawLine([0, -100], [0, 100])

turtle.done()
