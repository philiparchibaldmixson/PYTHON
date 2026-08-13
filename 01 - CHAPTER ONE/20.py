import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Front face
front = [(-50, -50), (50, -50), (50, 50), (-50, 50)]
# Back face (offset up-right)
back  = [(-20, -20), (80, -20), (80, 80), (-20, 80)]

def draw_rect(pts):
    t.penup()
    t.goto(pts[0])
    t.pendown()
    for p in pts[1:]:
        t.goto(p)
    t.goto(pts[0])

draw_rect(front)
draw_rect(back)

# Connect the four corners
for f, b in zip(front, back):
    t.penup(); t.goto(f)
    t.pendown(); t.goto(b)

turtle.done()