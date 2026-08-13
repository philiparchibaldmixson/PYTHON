import turtle
import random
import math

# Circle properties
cx, cy = 0, 0
radius = 100

# Randomly generate a point within the bounding square
x = random.uniform(cx - radius, cx + radius)
y = random.uniform(cy - radius, cy + radius)

# Check if point is inside the circle
distance = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
inside = distance <= radius

# Draw with turtle
turtle.speed(0)
turtle.penup()

# Draw the circle
turtle.goto(cx, cy - radius)
turtle.pendown()
turtle.circle(radius)
turtle.penup()

# Draw the bounding square
turtle.goto(cx - radius, cy - radius)
turtle.pendown()
turtle.color("gray")
for _ in range(4):
    turtle.forward(radius * 2)
    turtle.left(90)
turtle.penup()

# Draw the point
turtle.color("red" if inside else "blue")
turtle.goto(x, y)
turtle.dot(8)

# Display message
turtle.color("black")
turtle.goto(-150, -160)
message = f"Point ({x:.1f}, {y:.1f}) is {'inside' if inside else 'outside'} the circle"
turtle.write(message, font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()
