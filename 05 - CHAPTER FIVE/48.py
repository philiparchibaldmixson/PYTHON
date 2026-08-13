import turtle

turtle.speed(0)

for i in range(1, 11):
    radius = i * 15
    turtle.penup()
    turtle.goto(0, -radius)
    turtle.pendown()
    turtle.circle(radius)

turtle.hideturtle()
turtle.done()
