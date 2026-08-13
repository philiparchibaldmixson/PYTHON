import turtle

x = float(input("Enter the x-coordinate of the center: "))
y = float(input("Enter the y-coordinate of the center: "))
width = float(input("Enter the width: "))
height = float(input("Enter the height: "))

turtle.penup()
turtle.goto(x - width / 2, y - height / 2)
turtle.pendown()

for _ in range(2):
    turtle.forward(width)
    turtle.left(90)
    turtle.forward(height)
    turtle.left(90)

turtle.done()