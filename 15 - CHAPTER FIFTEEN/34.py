import turtle

def hilbert(order, length, angle):
    if order == 0:
        return
    turtle.right(angle)
    hilbert(order - 1, length, -angle)
    turtle.forward(length)
    turtle.left(angle)
    hilbert(order - 1, length, angle)
    turtle.forward(length)
    hilbert(order - 1, length, angle)
    turtle.left(angle)
    turtle.forward(length)
    hilbert(order - 1, length, -angle)
    turtle.right(angle)

order = int(input("Enter the order: "))

size = 512
length = size / (2 ** order - 1)

turtle.title("Hilbert Curve")
turtle.speed(0)
turtle.hideturtle()
turtle.penup()
turtle.goto(-size / 2, -size / 2)
turtle.pendown()
turtle.tracer(0, 0)

hilbert(order, length, 90)

turtle.update()
turtle.done()
