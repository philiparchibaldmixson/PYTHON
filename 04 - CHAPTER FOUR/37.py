import turtle

x, y = eval(input("Enter a point (x, y): "))

# Rectangle properties
cx, cy = 0, 0
width, height = 100, 50

# Check if point is inside the rectangle
inside = (cx - width / 2 <= x <= cx + width / 2 and
          cy - height / 2 <= y <= cy + height / 2)

# Draw with turtle
turtle.speed(0)
turtle.penup()

# Draw the rectangle
turtle.goto(cx - width / 2, cy - height / 2)
turtle.pendown()
for _ in range(2):
    turtle.forward(width)
    turtle.left(90)
    turtle.forward(height)
    turtle.left(90)
turtle.penup()

# Draw the point
turtle.color("red" if inside else "blue")
turtle.goto(x, y)
turtle.dot(8)

# Display message
turtle.color("black")
turtle.goto(-150, -80)
message = f"Point ({x}, {y}) is {'in' if inside else 'not in'} the rectangle"
turtle.write(message, font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()
