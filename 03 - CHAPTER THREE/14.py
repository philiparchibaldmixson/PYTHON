import turtle

radius = int(input("Enter the radius of the rings: "))

turtle.title("Olympic Rings")
turtle.speed(0)
turtle.pensize(3)

# Horizontal step between adjacent ring centers (slight overlap)
step = radius * 1.8
# Vertical distance between the two rows
dy = radius * 1.5

# Five rings: (center_x, center_y, color)
rings = [
    (-step,       dy / 2, "blue"),
    (0,           dy / 2, "black"),
    (step,        dy / 2, "red"),
    (-step / 2,  -dy / 2, "yellow"),
    (step / 2,   -dy / 2, "green"),
]

# Draw each ring; turtle.circle() starts from the bottom of the circle
for cx, cy, color in rings:
    turtle.penup()
    turtle.goto(cx, cy - radius)
    turtle.pendown()
    turtle.color(color)
    turtle.circle(radius)

turtle.hideturtle()
turtle.done()
