import turtle

turtle.title("Smiley Face")
turtle.speed(0)

# --- Face: large yellow filled circle ---
turtle.penup()
turtle.goto(0, -100)
turtle.pendown()
turtle.color("black", "yellow")
turtle.begin_fill()
turtle.circle(100)
turtle.end_fill()

# --- Left eye ---
turtle.penup()
turtle.goto(-35, 20)
turtle.pendown()
turtle.color("black", "black")
turtle.begin_fill()
turtle.circle(10)
turtle.end_fill()

# --- Right eye ---
turtle.penup()
turtle.goto(25, 20)
turtle.pendown()
turtle.begin_fill()
turtle.circle(10)
turtle.end_fill()

# --- Smile: arc that curves downward
# Heading -60° + circle(40, 120°) produces an arc centered at (0,0),
# running from (-35, -20) down to (0, -40) and back up to (35, -20)
turtle.penup()
turtle.goto(-35, -20)
turtle.setheading(-60)
turtle.pendown()
turtle.pensize(2)
turtle.circle(40, 120)

turtle.hideturtle()
turtle.done()
