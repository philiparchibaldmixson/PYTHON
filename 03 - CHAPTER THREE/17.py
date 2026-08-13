import math
import turtle

x1, y1 = eval(input("Enter point p1 (x1, y1): "))
x2, y2 = eval(input("Enter point p2 (x2, y2): "))
x3, y3 = eval(input("Enter point p3 (x3, y3): "))

# Compute side lengths (Heron's formula from Exercise 2.14)
a = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
b = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
c = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)
s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

# Draw the triangle
turtle.title("Triangle Area")
turtle.penup()
turtle.goto(x1, y1)
turtle.pendown()
turtle.goto(x2, y2)
turtle.goto(x3, y3)
turtle.goto(x1, y1)

# Display the area below the lowest vertex
lowest_y = min(y1, y2, y3)
center_x = (x1 + x2 + x3) / 3
turtle.penup()
turtle.goto(center_x - 50, lowest_y - 20)
turtle.write(f"Area = {area:.2f}", font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()
