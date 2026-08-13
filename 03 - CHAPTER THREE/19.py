import turtle

x1, y1 = eval(input("Enter point p1 (x1, y1): "))
x2, y2 = eval(input("Enter point p2 (x2, y2): "))

turtle.title("Draw a Line")

# Draw the line
turtle.penup()
turtle.goto(x1, y1)
turtle.pendown()
turtle.goto(x2, y2)

# Label the endpoints with their coordinates
OFFSET = 8
turtle.penup()
turtle.goto(x1 + OFFSET, y1 + OFFSET)
turtle.write(f"({x1}, {y1})", font=("Arial", 11, "normal"))
turtle.goto(x2 + OFFSET, y2 + OFFSET)
turtle.write(f"({x2}, {y2})", font=("Arial", 11, "normal"))

turtle.hideturtle()
turtle.done()
