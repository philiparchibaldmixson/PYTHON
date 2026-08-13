import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

p1 = (-39, 48)
p2 = (50, -50)

# Draw the red line
t.penup()
t.goto(p1)
t.pendown()
t.pencolor("red")
t.goto(p2)

# Label point 1
t.penup()
t.goto(p1)
t.write(f"({p1[0]}, {p1[1]})", align="left", font=("Arial", 12, "normal"))

# Label point 2
t.goto(p2)
t.write(f"({p2[0]}, {p2[1]})", align="left", font=("Arial", 12, "normal"))

turtle.done()