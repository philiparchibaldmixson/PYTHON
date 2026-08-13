import turtle
import math

x = float(input("Enter the x-coordinate of the center: "))
y = float(input("Enter the y-coordinate of the center: "))
radius = float(input("Enter the radius: "))

area = math.pi * radius ** 2

turtle.penup()
turtle.goto(x, y - radius)
turtle.pendown()
turtle.circle(radius)

turtle.penup()
turtle.goto(x, y)
turtle.write(f"Area = {area:.2f}", align="center")

turtle.done()