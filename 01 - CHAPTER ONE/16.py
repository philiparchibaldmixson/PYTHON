import turtle

t = turtle.Turtle()
t.speed(0)

r = 75  # radius

# Centers of the four circles
centers = [
    (-r,  r),   # top-left
    ( r,  r),   # top-right
    (-r, -r),   # bottom-left
    ( r, -r),   # bottom-right
]

def draw_circle(cx, cy, radius):
    t.penup()
    t.goto(cx, cy - radius)  # bottom of circle
    t.pendown()
    t.circle(radius)

for cx, cy in centers:
    draw_circle(cx, cy, r)

turtle.done()