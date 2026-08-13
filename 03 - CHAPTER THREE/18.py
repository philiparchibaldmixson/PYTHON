import math
import turtle

x1, y1 = eval(input("Enter point p1 (x1, y1): "))
x2, y2 = eval(input("Enter point p2 (x2, y2): "))
x3, y3 = eval(input("Enter point p3 (x3, y3): "))

# Side lengths opposite each vertex
a = math.sqrt((x2 - x3) ** 2 + (y2 - y3) ** 2)  # opposite p1
b = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)  # opposite p2
c = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)  # opposite p3

# Angles (law of cosines) in degrees
A = math.degrees(math.acos((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
B = math.degrees(math.acos((a ** 2 + c ** 2 - b ** 2) / (2 * a * c)))
C = math.degrees(math.acos((a ** 2 + b ** 2 - c ** 2) / (2 * a * b)))

print(f"The three angles are {A:.1f}, {B:.1f}, {C:.1f}")

# Draw the triangle
turtle.title("Triangle Angles")
turtle.penup()
turtle.goto(x1, y1)
turtle.pendown()
turtle.goto(x2, y2)
turtle.goto(x3, y3)
turtle.goto(x1, y1)

# Display each angle near its vertex (offset slightly so it doesn't overlap the lines)
OFFSET = 15
turtle.penup()

for (vx, vy), angle in ((x1, y1), A), ((x2, y2), B), ((x3, y3), C):
    turtle.goto(vx + OFFSET, vy + OFFSET)
    turtle.write(f"{angle:.1f}°", font=("Arial", 11, "normal"))

turtle.hideturtle()
turtle.done()
