import turtle

def drawTree(length, order):
    if order == 0:
        return
    turtle.pensize(max(1, order // 2))
    turtle.forward(length)
    turtle.left(30)
    drawTree(length * 0.65, order - 1)
    turtle.right(60)
    drawTree(length * 0.65, order - 1)
    turtle.left(30)
    turtle.backward(length)   # restore position for parent branch

order = int(input("Enter the order: "))

turtle.title("Recursive Tree")
turtle.speed(0)
turtle.hideturtle()
turtle.penup()
turtle.goto(0, -250)
turtle.setheading(90)   # face upward
turtle.pendown()
drawTree(120, order)
turtle.done()
