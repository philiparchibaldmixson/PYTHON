import turtle

turtle.title("STOP Sign")
turtle.speed(0)

# Draw the red octagon (a STOP sign has 8 sides)
# Exterior turning angle = 360 / 8 = 45 degrees
# Start bottom-left so the shape is roughly centered on screen
turtle.penup()
turtle.goto(-50, -120)
turtle.pendown()

turtle.color("black", "red")   # outline black, fill red
turtle.begin_fill()
for _ in range(8):
    turtle.forward(100)
    turtle.left(45)
turtle.end_fill()

# Write STOP in white, centered inside the octagon
turtle.penup()
turtle.goto(-46, -18)
turtle.color("white")
turtle.write("STOP", font=("Arial", 36, "bold"))

turtle.hideturtle()
turtle.done()
