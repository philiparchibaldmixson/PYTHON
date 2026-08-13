import turtle
import math

turtle.speed(0)
turtle.hideturtle()

# Draw x-axis
turtle.penup()
turtle.goto(-200, 0)
turtle.pendown()
turtle.goto(200, 0)

# Draw y-axis
turtle.penup()
turtle.goto(0, -75)
turtle.pendown()
turtle.goto(0, 75)

# Axis labels
turtle.penup()
turtle.goto(-100, -15)
turtle.write("-2\u03c0", font=("Arial", 11, "normal"))

turtle.goto(0, -15)
turtle.write("0", font=("Arial", 11, "normal"))

turtle.goto(100, -15)
turtle.write("2\u03c0", font=("Arial", 11, "normal"))

turtle.goto(5, 55)
turtle.write("1", font=("Arial", 11, "normal"))

turtle.goto(5, -62)
turtle.write("-1", font=("Arial", 11, "normal"))

# Plot sine curve in red
turtle.pencolor("red")
turtle.penup()
turtle.goto(-175, 0)
turtle.pendown()
for x in range(-175, 176):
    turtle.goto(x, 50 * math.sin((x / 100) * 2 * math.pi))

# Plot cosine curve in blue
turtle.pencolor("blue")
turtle.penup()
turtle.goto(-175, 50 * math.cos((-175 / 100) * 2 * math.pi))
turtle.pendown()
for x in range(-175, 176):
    turtle.goto(x, 50 * math.cos((x / 100) * 2 * math.pi))

turtle.done()
