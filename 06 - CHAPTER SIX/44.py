import turtle


def drawPoint(x, y, color="black"):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.dot(2, color)


turtle.speed(1)
turtle.showturtle()

X_SCALE = 50   # pixels per unit on x-axis
Y_SCALE = 10   # pixels per unit on y-axis

# Draw x-axis
turtle.penup()
turtle.goto(-175, 0)
turtle.pendown()
turtle.goto(175, 0)

# Draw y-axis
turtle.penup()
turtle.goto(0, -20)
turtle.pendown()
turtle.goto(0, 120)

# x-axis tick labels: -3 to 3
for i in range(-3, 4):
    if i != 0:
        x = i * X_SCALE
        turtle.penup()
        turtle.goto(x, -15)
        turtle.write(str(i), align="center", font=("Arial", 10, "normal"))

# y-axis tick labels
for y_val in [1, 4, 9]:
    turtle.penup()
    turtle.goto(5, y_val * Y_SCALE)
    turtle.write(str(y_val), font=("Arial", 10, "normal"))

# Origin label
turtle.penup()
turtle.goto(-15, -15)
turtle.write("0", font=("Arial", 10, "normal"))

# Plot f(x) = x^2 using drawPoint
for screen_x in range(-150, 151):
    x = screen_x / X_SCALE
    screen_y = (x ** 2) * Y_SCALE
    drawPoint(screen_x, screen_y, "red")

turtle.done()
