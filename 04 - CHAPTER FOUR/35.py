import turtle

x0, y0 = eval(input("Enter x0 and y0 for p0: "))
x1, y1 = eval(input("Enter x1 and y1 for p1: "))
x2, y2 = eval(input("Enter x2 and y2 for p2: "))

position = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)

if position > 0:
    result = "p2 is on the left side of the line"
elif position == 0:
    result = "p2 is on the line from p0 to p1"
else:
    result = "p2 is on the right side of the line"

print(result)

# Draw with turtle
turtle.speed(0)
turtle.penup()

# Draw line from p0 to p1
turtle.goto(x0, y0)
turtle.pendown()
turtle.goto(x1, y1)
turtle.penup()

# Mark p0
turtle.goto(x0, y0)
turtle.dot(6, "blue")
turtle.write(f"p0({x0},{y0})", font=("Arial", 10, "normal"))

# Mark p1
turtle.goto(x1, y1)
turtle.dot(6, "blue")
turtle.write(f"p1({x1},{y1})", font=("Arial", 10, "normal"))

# Mark p2
turtle.goto(x2, y2)
turtle.dot(6, "red")
turtle.write(f"p2({x2},{y2})", font=("Arial", 10, "normal"))

# Display result message
turtle.goto(-200, -200)
turtle.write(result, font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()
