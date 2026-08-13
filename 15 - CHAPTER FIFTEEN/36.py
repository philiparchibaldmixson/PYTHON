import turtle
import math

def midpoint(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

def draw_triangle(p1, p2, p3):
    turtle.penup()
    turtle.goto(p1)
    turtle.pendown()
    turtle.goto(p2)
    turtle.goto(p3)
    turtle.goto(p1)

def sierpinski(order, p1, p2, p3):
    draw_triangle(p1, p2, p3)
    if order > 0:
        mid1 = midpoint(p1, p2)
        mid2 = midpoint(p2, p3)
        mid3 = midpoint(p1, p3)
        sierpinski(order - 1, p1, mid1, mid3)
        sierpinski(order - 1, mid1, p2, mid2)
        sierpinski(order - 1, mid3, mid2, p3)

order = int(input("Enter the order: "))

size = 400
p1 = (0,        size * math.sqrt(3) / 3)
p2 = (-size / 2, -size * math.sqrt(3) / 6)
p3 = ( size / 2, -size * math.sqrt(3) / 6)

turtle.title("Sierpinski Triangle")
turtle.speed(0)
turtle.hideturtle()
turtle.tracer(0, 0)

sierpinski(order, p1, p2, p3)

turtle.update()
turtle.done()
